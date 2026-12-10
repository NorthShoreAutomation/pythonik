"""Workflows: one call for a task that takes several iconik calls.

    from pythonik import workflows
    from pythonik.friendly import Iconik

    ik = Iconik(app_id, auth_token)
    made = workflows.create_asset(
        ik,
        title="Interview",
        files=[{"storage_id": storage_id, "path": "media/2026/interview.mov"}],
        metadata={"view_id": view_id, "values": {"Reporter": "Ada"}},
    )
    print(made.asset_id, made.file_ids, made.warnings)
    whole = workflows.read_asset(ik, made.asset_id)
    print(whole.asset["title"], len(whole.formats), whole.storages.keys())
    found = workflows.find_asset(ik, storage_id=storage_id, path="media/2026/interview.mov")
    print([match["asset_id"] for match in found.matches])
    workflows.update_asset(ik, made.asset_id, title="Interview, final cut")
    again = workflows.publish_asset(
        ik,
        title="Interview",
        files=[{"storage_id": storage_id, "path": "media/2026/interview.mov"}],
    )
    print(again.action, again.asset_id)  # "updated": the file already has an asset
    workflows.purge_asset(ik, made.asset_id)

`create_asset` makes an asset with its format, file sets, file records and
metadata. `purge_asset` removes an asset and its records from iconik and keeps
its media on storage, unless it is called with `delete_source=True`.
`read_asset` reads all of an asset back: the asset, its formats, file sets,
files, storages and metadata. `find_asset` looks up the file records at one
path on a storage, which answers "does this file already have an asset".
`update_asset` changes an existing asset and any of its parts: only what you
give is touched. `publish_asset` makes the asset when its files have none yet
and updates it when they do, so it can be run again.
All six take the friendly client, `pythonik.friendly.Iconik`. `create_asset`,
`purge_asset` and `update_asset` return a `Result`, `publish_asset` a
`PublishResult`, the others a `ReadResult` and a `FindResult`.

Two things can go wrong, and they are different errors:

* `InputError` (a `ValueError`): an argument is wrong. It is raised before
  any call to iconik, so nothing was made. `.input` names the argument, for
  example `files[1].path`.
* `WorkflowError`: a step failed and the workflow stopped there. `.kind`
  says why ("iconik-refused", "no-answer", "bad-answer", one of the
  workflow's own stops), `.safe_to_run_again` whether the same call can
  simply be made again. `.result` holds every ID
  made before the failure, and those objects are still in iconik unless you
  asked for `clean_up_on_failure`. For a read, `.result` holds what was read
  before the failure.

Ctrl-C inside a workflow raises `WorkflowCancelled`, after any clean up that
was asked for. It is a `KeyboardInterrupt`, not a `WorkflowError`, so
`except WorkflowError` does not swallow it, and it has the same fields, with
the kind "cancelled".

What `create_asset` and `purge_asset` do not do:

* It never checks whether the asset or a file already exists. Calling
  `create_asset` twice makes two assets, even with the same `external_id`
  and paths, and the same file listed twice makes two file sets and two file
  records. What it does read first is the metadata view, the collection and
  the storages you named, so a wrong ID fails before anything is made.
* It uploads no bytes. It only records where the files are.
* It never resends a request. A step that got no answer is not tried again,
  because iconik may already have made the object.
"""

# Hand-written, not generated. The contract (inputs, steps, the exact iconik
# calls, the refusal messages and the shared test cases) is workflows/*.json
# and workflows/README.md in the iconik-sdk-generator repo. The Go, CLI and
# TypeScript implementations follow the same contract and pass the same cases.

import codecs
import json
import math
import re
import time
from dataclasses import dataclass, field

import httpx

from .friendly import Iconik

__all__ = [
    "create_asset",
    "purge_asset",
    "read_asset",
    "find_asset",
    "update_asset",
    "publish_asset",
    "Result",
    "PublishResult",
    "ReadResult",
    "FindResult",
    "WorkflowError",
    "WorkflowCancelled",
    "InputError",
    "STEPS",
]

# Step names, exactly as the contract spells them. They are what
# `Result.steps_completed` and `WorkflowError.step` report.
CREATE_THE_ASSET = "create-the-asset"
CREATE_THE_FORMAT = "create-the-format"
CREATE_THE_FILE_SET = "create-the-file-set"
CREATE_THE_FILE_RECORD = "create-the-file-record"
WRITE_THE_METADATA = "write-the-metadata"
REMOVE_THE_FILE_SETS = "remove-the-file-sets"
CONFIRM_THE_FILE_SETS_ARE_GONE = "confirm-the-file-sets-are-gone"
DELETE_THE_ASSET = "delete-the-asset"
PURGE_THE_ASSET = "purge-the-asset"
READ_THE_ASSET = "read-the-asset"
READ_THE_FORMATS = "read-the-formats"
READ_THE_FILE_SETS = "read-the-file-sets"
READ_THE_FILES = "read-the-files"
READ_THE_STORAGES = "read-the-storages"
READ_THE_METADATA = "read-the-metadata"
READ_THE_METADATA_BY_VIEW = "read-the-metadata-by-view"
READ_THE_PROXIES = "read-the-proxies"
READ_THE_KEYFRAMES = "read-the-keyframes"
FIND_THE_FILE_RECORDS = "find-the-file-records"
CHANGE_THE_ASSET = "change-the-asset"
CHANGE_THE_FORMAT = "change-the-format"
CHANGE_THE_FILE_SET = "change-the-file-set"
CHANGE_THE_FILE_RECORD = "change-the-file-record"
REMOVE_THE_FILE_RECORD = "remove-the-file-record"
REMOVE_THE_FILE_SET = "remove-the-file-set"
PURGE_THE_FILE_SET = "purge-the-file-set"
ADD_TO_COLLECTION = "add-to-collection"
REMOVE_FROM_COLLECTION = "remove-from-collection"
CHECK_THE_VIEW_EXISTS = "check-the-view-exists"
CHECK_THE_COLLECTION_EXISTS = "check-the-collection-exists"
CHECK_THE_STORAGE_EXISTS = "check-the-storage-exists"
# the reads that prove what the caller named exists, before the first change
_CHECKS = (CHECK_THE_VIEW_EXISTS, CHECK_THE_COLLECTION_EXISTS, CHECK_THE_STORAGE_EXISTS)

#: workflow name -> the names of its steps, in the order they are defined
STEPS = {
    "create-asset": [
        *_CHECKS,
        CREATE_THE_ASSET,
        CREATE_THE_FORMAT,
        CREATE_THE_FILE_SET,
        CREATE_THE_FILE_RECORD,
        WRITE_THE_METADATA,
        REMOVE_THE_FILE_SETS,
        CONFIRM_THE_FILE_SETS_ARE_GONE,
        DELETE_THE_ASSET,
        PURGE_THE_ASSET,
    ],
    "purge-asset": [
        REMOVE_THE_FILE_SETS,
        CONFIRM_THE_FILE_SETS_ARE_GONE,
        DELETE_THE_ASSET,
        PURGE_THE_ASSET,
    ],
    "read-asset": [
        READ_THE_ASSET,
        READ_THE_FORMATS,
        READ_THE_FILE_SETS,
        READ_THE_FILES,
        READ_THE_STORAGES,
        READ_THE_METADATA,
        READ_THE_METADATA_BY_VIEW,
        READ_THE_PROXIES,
        READ_THE_KEYFRAMES,
    ],
    "find-asset": [FIND_THE_FILE_RECORDS],
    "update-asset": [
        READ_THE_ASSET,
        *_CHECKS,
        CHANGE_THE_ASSET,
        CHANGE_THE_FORMAT,
        CHANGE_THE_FILE_SET,
        CHANGE_THE_FILE_RECORD,
        READ_THE_FORMATS,
        CREATE_THE_FORMAT,
        CREATE_THE_FILE_SET,
        CREATE_THE_FILE_RECORD,
        REMOVE_THE_FILE_RECORD,
        REMOVE_THE_FILE_SET,
        PURGE_THE_FILE_SET,
        WRITE_THE_METADATA,
        ADD_TO_COLLECTION,
        REMOVE_FROM_COLLECTION,
    ],
    "publish-asset": [
        FIND_THE_FILE_RECORDS,
        READ_THE_ASSET,
        *_CHECKS,
        CREATE_THE_ASSET,
        CHANGE_THE_ASSET,
        READ_THE_FORMATS,
        CREATE_THE_FORMAT,
        CREATE_THE_FILE_SET,
        CREATE_THE_FILE_RECORD,
        WRITE_THE_METADATA,
        ADD_TO_COLLECTION,
        REMOVE_THE_FILE_SETS,
        CONFIRM_THE_FILE_SETS_ARE_GONE,
        DELETE_THE_ASSET,
        PURGE_THE_ASSET,
    ],
}

# a step that makes an object: an answer without the new id is a failure,
# because every later step, and the caller, needs that id
_MAKES_AN_ID = (CREATE_THE_ASSET, CREATE_THE_FORMAT, CREATE_THE_FILE_SET, CREATE_THE_FILE_RECORD)
_FILE_STATUSES = (
    "OPEN",
    "GROWING",
    "AWAITED",
    "CLOSED",
    "FAILED",
    "ARCHIVED",
    "MISSING",
    "REDISCOVERED",
    "DELETED",
)
_UUID = re.compile(r"[0-9a-fA-F]{8}(-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}")
# what "whitespace" means in the contract; str.strip() alone would also strip
# characters the other languages do not
_BLANK = " \t\n\r"
_MAX_SIZE = 9007199254740991
_INCLUDES = ("proxies", "keyframes")
# iconik silently answers at most 100 objects a page, whatever is asked for
_MAX_PAGE_SIZE = 100
# how often, and how many seconds apart, iconik is asked whether an asset's file
# records are gone before the asset is purged
_CONFIRM_ROUNDS = 30
_CONFIRM_WAIT = 2
_STILL_LISTED = (
    "the file records are still listed, so the asset was not purged and its media is untouched"
)
_DELETED = "the asset is deleted"
# publish_asset: followed by the asset IDs, sorted and joined by ", "
_SEVERAL_ASSETS = "the files are on more than one asset: "
_ANOTHER_ASSET = "the files are already on another asset: "
# `WorkflowError.kind`. The first three are set from the status; the others
# are the workflow's own stops, which carry no status
_REFUSED, _NO_ANSWER, _BAD_ANSWER = "iconik-refused", "no-answer", "bad-answer"
_CANCELLED = "cancelled"
# a stop the workflow decides on from a good answer: its fixed detail -> its kind
_VERDICTS = {_STILL_LISTED: "file-records-still-listed", _DELETED: "asset-is-deleted"}
# httpx errors that are not a RequestError (StreamError is not an HTTPError)
# UnicodeError: an ID iconik answered that cannot be written in a URL (a lone
# surrogate), met while building the next request
_HTTPX_ERRORS = (httpx.HTTPError, httpx.StreamError, httpx.InvalidURL, UnicodeError)


def _not_strict_json(constant):
    # NaN, Infinity and -Infinity are not JSON; the other languages refuse them
    raise ValueError(f"{constant} is not JSON")


@dataclass
class Result:
    """What a workflow made. On a failure it holds everything made so far.

    asset_id         the asset. None only in a failure of create-the-asset.
                     When that step got no answer, or an answer with no id,
                     the asset may exist in iconik without its ID being known.
                     The same goes for a format, file set or file record
                     whose create step got no answer: it is not listed here
    format_id        the ORIGINAL format. None when no files were given
    version_id       the asset version the files belong to. None when no files
                     were given (the asset has a version; it is not read)
    file_set_ids     one file set ID per file, in the order of `files`
    file_ids         one file record ID per file, in the order of `files`
    warnings         things that did not fail the call but that you should
                     know: metadata fields that were not saved, a failed clean up
    steps_completed  one name per call that succeeded, in the order they ran,
                     clean up steps included. It counts calls, not distinct
                     steps: the two file steps repeat once per file. A failed
                     step is never listed
    metadata_not_saved
                     names of the metadata fields iconik did not save, sorted.
                     Each also has a line in `warnings`

    `purge_asset` only fills `asset_id` and `steps_completed`. From
    `update_asset`, `asset_id` is the asset that was changed, `format_id` and
    `version_id` are those of the ORIGINAL format the added files were put
    under (found or made), and the two lists hold what was made for
    `files["add"]`.
    """

    asset_id: str | None = None
    format_id: str | None = None
    version_id: str | None = None
    file_set_ids: list = field(default_factory=list)
    file_ids: list = field(default_factory=list)
    warnings: list = field(default_factory=list)
    steps_completed: list = field(default_factory=list)
    metadata_not_saved: list = field(default_factory=list)


@dataclass
class PublishResult(Result):
    """What `publish_asset` did: the fields of a `Result`, and

    action  "created" when a new asset was made (the other fields are then
            those of `create_asset`), "updated" when an existing asset was
            changed. In a failure: the one that was running, or None when
            the failure came before that was decided, while the files were
            looked up

    After an update, `file_set_ids` and `file_ids` still have one entry per
    file, in the order of `files`: the IDs already on the asset for a file
    that was found there (its first file record, in iconik's order), the new
    IDs for a file that was added. `format_id` is the format of the added
    files, or of the first file found when none was added. In a failure the
    lists stop at the file that was not added.
    """

    action: str | None = None


@dataclass
class ReadResult:
    """What `read_asset` read. On a failure it holds what was read so far.

    Every object is the dict iconik answered: every field it sent, also the
    ones the generated models do not know, with nothing renamed.

    asset                 the asset. None only in a failure of read-the-asset
    collection_ids        IDs of the collections the asset is in
    formats               the formats, in iconik's order. Each has a
                          `file_sets` list added, and each file set a `files`
                          list
    unattached_file_sets  file sets whose format is not in `formats`. Each has
                          its `files` list, and a line in `warnings`
    unattached_files      files whose file set was not read, each with a line
                          in `warnings`
    storages              storage ID -> the storage, for every storage a file
                          set or a file is on. A storage that no longer exists
                          is left out and gets a line in `warnings`
    metadata              field name -> what iconik stores for it. {} when the
                          asset has no metadata. None only in a failure before
                          the metadata was read
    proxies, keyframes    lists when asked for with `include`, otherwise None.
                          Their objects carry signed download URLs that work
                          for a limited time: do not log them
    warnings              things that did not fail the call but that you
                          should know
    steps_completed       names of the steps that succeeded, once per call, in
                          the order they ran. A failed step is never listed
    """

    asset: dict | None = None
    collection_ids: list = field(default_factory=list)
    formats: list = field(default_factory=list)
    unattached_file_sets: list = field(default_factory=list)
    unattached_files: list = field(default_factory=list)
    storages: dict = field(default_factory=dict)
    metadata: dict | None = None
    proxies: list | None = None
    keyframes: list | None = None
    warnings: list = field(default_factory=list)
    steps_completed: list = field(default_factory=list)


@dataclass
class FindResult:
    """What `find_asset` found.

    matches          one dict per file record at the path, in iconik's order:
                     `asset_id`, `file_id`, `file_set_id`, `format_id` and
                     `status` (the file record's status). Each is a str that
                     is not empty, or None when the record has no such value.
                     Empty when no file record is at the path, and in a failure
    steps_completed  "find-the-file-records", once per page read
    """

    matches: list = field(default_factory=list)
    steps_completed: list = field(default_factory=list)


class InputError(ValueError):
    """An argument is wrong. Raised before any call to iconik: nothing was made.

    input    which argument, the way you wrote it: `title`, `files[1].path`,
             `metadata.values.Reporter`, `asset_id`
    message  what is wrong with it, for example
             `files[1].path "dir/" has no file name`. Also `str(error)`
    """

    def __init__(self, input, message):
        # both go to Exception so that pickle can rebuild the error
        super().__init__(input, message)
        self.input = input
        self.message = message

    def __str__(self):
        return self.message


class _Failure:
    """What `WorkflowError` and `WorkflowCancelled` share: the fields and the text."""

    def __init__(self, step, status, detail, result, kind=None):
        # four arguments, so that pickle can rebuild the error; the rest comes
        # back with its __dict__
        super().__init__(step, status, detail, result)
        self.step = step
        self.status = status
        self.detail = detail
        self.result = result
        self.kind = kind or (
            _NO_ANSWER if status is None else _BAD_ANSWER if 200 <= status < 300 else _REFUSED
        )
        self.file_index = None
        self.file_path = None
        self.file_list = None
        self.asset_ids = []
        self.cleaned_up = False
        self.clean_up_stopped_at = None
        self.safe_to_run_again = True
        self.updating = False  # set when an update failed, for the text below

    def __str__(self):
        text = self.step
        if self.file_index is not None:
            text += f" for {self.file_list}[{self.file_index}]"
            if self.file_path is not None:
                text += f' "{self.file_path}"'
        text += " was cancelled" if self.kind == _CANCELLED else " failed"
        if self.kind == _NO_ANSWER:
            text += " with no answer from iconik"
        elif self.status is not None:  # a stop of the workflow's own has none
            text += f" with status {self.status}"
        if self.detail is not None:
            detail = self.detail if isinstance(self.detail, str) else json.dumps(self.detail)
            # an error page can be many kilobytes; `.detail` keeps all of it
            text += ": " + (detail if len(detail) <= 500 else detail[:500] + "...")
        if not isinstance(self.result, Result):  # a read made nothing to report on
            return text
        asset = self.result.asset_id
        # publish_asset still looking, or a check: both come before the first change
        if self.step in (FIND_THE_FILE_RECORDS, *_CHECKS):
            return f"{text}; nothing was made or changed"
        if self.updating:
            return f"{text}; the update of asset {asset} stopped there and nothing was undone"
        # only purge_asset reports these
        if self.step in STEPS["purge-asset"]:
            return f"{text}; asset {asset} was not purged"
        if not asset:
            # only a refusal says that nothing was made
            if self.kind != _REFUSED:
                return f"{text}; the asset may exist in iconik, but its ID is not known"
            return f"{text}; no asset was made"
        if self.cleaned_up:
            return f"{text}; asset {asset} was deleted and purged"
        failed = [w for w in self.result.warnings if w.startswith("clean up failed")]
        return f"{text}; asset {asset} was left in place" + (f" ({failed[0]})" if failed else "")


class WorkflowError(_Failure, Exception):
    """A step failed and the workflow stopped there.

    step        name of the failed step, for example "create-the-file-record"
    kind        why it failed:
                  "iconik-refused"  iconik answered with an error status
                  "no-answer"       no answer arrived (network error, timeout).
                                    A create step may still have made its object
                  "bad-answer"      iconik answered 2xx, but not with something
                                    usable (not JSON, no id, the wrong shape)
                  "asset-is-deleted", "files-on-several-assets",
                  "files-on-another-asset", "file-records-still-listed"
                                    the workflow itself decided to stop
                  "cancelled"       only on a `WorkflowCancelled`: Ctrl-C
    status      the HTTP status iconik answered, also when the answer was not
                JSON (a 502 page). None for "no-answer" (`__cause__` is then
                the httpx error), for the workflow's own stops and for
                "cancelled"
    detail      the answer's body: decoded JSON, or its text when it is not
                JSON, or None when it is empty. With no answer, the error
                text. For a stop of the workflow's own, its fixed text
    file_index  position in `files` (from 0) of the file being made when a
                file step failed, otherwise None. In `update_asset`, the
                position in the list the failed step was working through.
                At "check-the-storage-exists": the first file that names
                the storage
    file_list   name of the list `file_index` is a position in: "files", or
                in `update_asset` for example "file_sets.remove". None when
                `file_index` is None
    file_path   the path of that file as you gave it, when `file_list` is
                "files" or "files.add", otherwise None
    asset_ids   the asset IDs the detail names, lower case and sorted, for
                "files-on-several-assets" and "files-on-another-asset".
                Otherwise []
    result      the partial `Result`: every ID made before the failure. For
                `read_asset` and `find_asset`, the partial `ReadResult` or
                `FindResult`: what was read before the failure
    cleaned_up  True when the half-made asset was deleted and purged
    clean_up_stopped_at
                the clean up step that failed, when a clean up was started and
                did not finish. `purge_asset` on `result.asset_id` finishes
                it. Otherwise None
    safe_to_run_again
                True when the same call can be made again without making
                anything twice. False from `create_asset` when the asset was
                made (or may have been) and was not cleaned up, and from
                `update_asset` when it made a file set (or may have). From
                an update by `publish_asset` it is False only when a file
                set was left (or may have been) without its file record: the
                next publish finds every file that was added in full

    `str(error)` says all of that in one line.
    """


class WorkflowCancelled(_Failure, KeyboardInterrupt):
    """Ctrl-C inside a workflow, raised after any clean up that was asked for.

    A `KeyboardInterrupt`, and not a `WorkflowError`: `except WorkflowError`
    and `except Exception` do not catch it, so a loop over many assets stops.
    It has every field of `WorkflowError`, with `kind` "cancelled" and
    `status` None. `__cause__` is the interrupt itself. When the Ctrl-C came
    during the clean up of a step that had failed, `step` is the clean up
    step and `__cause__` is that step's `WorkflowError`.
    """


# every `except` that adds to a failure on its way out takes both
_FAILED = (WorkflowError, WorkflowCancelled)


def _cancelled(step, result):
    return WorkflowCancelled(step, None, "KeyboardInterrupt", result, _CANCELLED)


def _refuse(where, problem):
    raise InputError(where, f"{where} {problem}")


def _string(where, value):
    if value is None:
        _refuse(where, "is required")
    if not isinstance(value, str):
        _refuse(where, "must be a string")


def _uuid(where, value):
    """`value` in lower case, which is how every ID you give is sent to iconik."""
    # iconik answers a malformed ID with a 400 or a 500, but only after the
    # asset already exists
    _string(where, value)
    if not _UUID.fullmatch(value):
        _refuse(where, f'"{value}" is not a UUID')
    return value.lower()


def _known(where, given, allowed):
    for name in sorted(set(given) - set(allowed)):
        _refuse(f"{where}{name}", f"is not an input (allowed: {', '.join(allowed)})")


def _split(path):
    """(directory, file name) of a storage path."""
    # iconik refuses a directory that starts with /, so a leading separator
    # can never be meant literally
    path = path.lstrip("/\\")
    # a / anywhere means a POSIX storage, where \ is a legal character of a
    # name; only a path without any / is a Windows one
    separator = "/" if "/" in path else "\\"
    cut = path.rfind(separator)
    # iconik stores a directory without the / and \ it ends in, of either
    # kind, but does not find it with them (tested live 2026-12-10: "D\\dbl\"
    # and "D/odd\" both found nothing), so they are never sent
    return path[: max(cut, 0)].rstrip("/\\"), path[cut + 1 :]


def _checked_path(where, path):
    """(directory, file name) of a storage path that passed the checks."""
    _string(where, path)
    # catches "media\tapes" typed where "media\\tapes" was meant
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in path):
        _refuse(where, "contains a control character")
    directory, name = _split(path)
    # iconik answers an empty file name with a 500, after the asset and
    # format exist
    if not name.strip(_BLANK):
        _refuse(where, f'"{path}" has no file name')
    return directory, name


def _checked_page_size(page_size):
    if page_size is None:
        return _MAX_PAGE_SIZE
    if isinstance(page_size, bool) or not isinstance(page_size, int):
        _refuse("page_size", "must be an integer")
    if page_size < 1:
        _refuse("page_size", "must not be less than 1")
    if page_size > _MAX_PAGE_SIZE:
        _refuse("page_size", f"must not be more than {_MAX_PAGE_SIZE}")
    return page_size


def _checked_size(where, size):
    if isinstance(size, bool) or not isinstance(size, int):
        _refuse(where, "must be an integer")
    if size < 0:
        _refuse(where, "must not be negative")
    # the largest whole number JSON keeps exact in every language (2^53 - 1)
    if size > _MAX_SIZE:
        _refuse(where, f"must not be more than {_MAX_SIZE}")


def _checked_status(where, status):
    if not isinstance(status, str) or status not in _FILE_STATUSES:
        _refuse(where, f"must be one of {', '.join(_FILE_STATUSES)}")


def _list(where, value):
    if value is None:
        return []
    if not isinstance(value, (list, tuple)):
        _refuse(where, "must be a list")
    return value


def _checked_files(files, where="files"):
    """`files` as a list of (storage_id, path, directory, name, size, status)."""
    out = []
    for index, file in enumerate(_list(where, files)):
        at = f"{where}[{index}]"
        if not isinstance(file, dict):
            _refuse(at, "must be an object")
        _known(f"{at}.", file, ("storage_id", "path", "size", "status"))
        storage_id = _uuid(f"{at}.storage_id", file.get("storage_id"))
        path = file.get("path")
        directory, name = _checked_path(f"{at}.path", path)
        size = file.get("size")
        size = 0 if size is None else size
        _checked_size(f"{at}.size", size)
        status = file.get("status")
        status = "CLOSED" if status is None or status == "" else status
        _checked_status(f"{at}.status", status)
        out.append((storage_id, path, directory, name, size, status))
    return out


def _checked_metadata(metadata):
    """(view_id, {field name: list of values}), field names sorted."""
    if metadata is None:
        return None, {}
    if not isinstance(metadata, dict):
        _refuse("metadata", "must be an object")
    _known("metadata.", metadata, ("view_id", "values"))
    view_id = _uuid("metadata.view_id", metadata.get("view_id"))
    values = metadata.get("values")
    values = {} if values is None else values
    if not isinstance(values, dict):
        _refuse("metadata.values", "must be an object")
    out = {}
    # sorted, so that the first bad field reported and the order of the
    # warnings are the same in every language (a Go map has no order)
    for name in sorted(values):
        value = values[name]
        items = list(value) if isinstance(value, (list, tuple)) else [value]
        # iconik refuses anything else with a 400, after the asset and files
        # exist. bool is an int; NaN and infinity cannot be sent as JSON
        if not all(
            isinstance(v, (str, int)) or (isinstance(v, float) and math.isfinite(v))
            for v in items
        ):
            _refuse(
                f"metadata.values.{name}",
                "must be a string, a number or a boolean, or a list of those",
            )
        out[name] = items
    return view_id, out


def _friendly(ik):
    if not isinstance(ik, Iconik):
        raise TypeError(
            "the first argument must be a pythonik.friendly.Iconik client, "
            f"not {type(ik).__name__}"
        )


class _Body:
    """A request body sent exactly as the dict given.

    The friendly methods only call `body.to_dict()`, so this puts the dict on
    the wire unchanged, which is what the shared cases pin down.
    """

    def __init__(self, data):
        self._data = data

    def to_dict(self):
        return self._data


def _answer_inside(exc):
    """The answer the generated client was decoding when it raised, or None.

    The generated endpoint functions decode an answer into a model before they
    return, and raise from there on a body that is not JSON (a 502 page), a
    status they do not know, or JSON the model does not fit. The httpx
    response is a local named `response` in their frames, so it is read off
    the traceback. If the generator ever renames that local, the shared case
    with a 502 page fails the build.
    """
    tb = exc.__traceback__
    while tb:
        response = tb.tb_frame.f_locals.get("response")
        if isinstance(response, httpx.Response):
            return response
        tb = tb.tb_next
    return None


def _call(result, step, method, *args, _problem=None, **kwargs):
    """Run one step's iconik call; return its JSON object answer or raise.

    `_problem`, for a read step: given the decoded 2xx answer, the text of
    what is wrong with it, or None. A problem fails the step."""
    try:
        response = method(*args, **kwargs)
    # ponytail: Ctrl-C is caught where the time goes, in a call and in the wait
    # of a purge; one that lands between two calls comes through as it is
    except KeyboardInterrupt as exc:
        raise _cancelled(step, result) from exc
    # network error or timeout: no answer
    except httpx.RequestError as exc:
        raise WorkflowError(step, None, f"{type(exc).__name__}: {exc}", result) from exc
    except Exception as exc:
        response = _answer_inside(exc)
        if response is None:
            # any other httpx error is still the step failing, and the caller
            # needs the IDs made so far. InvalidURL: the request could not be
            # built, from an ID iconik answered that is too long for a URL
            if isinstance(exc, _HTTPX_ERRORS):
                raise WorkflowError(step, None, f"{type(exc).__name__}: {exc}", result) from exc
            # no answer was being read, so this is a bug here or in the
            # client, not an iconik failure: do not dress it up as one
            raise
    status = int(response.status_code)
    try:
        content = response.content
    except httpx.StreamError as exc:  # the answer arrived, its body could not be read
        raise WorkflowError(step, status, f"{type(exc).__name__}: {exc}", result) from exc
    # a byte-order mark is not part of the body, as JSON or as text
    content = content.removeprefix(codecs.BOM_UTF8)
    try:
        detail = json.loads(content, parse_constant=_not_strict_json) if content else None
    except ValueError:
        detail = content.decode("utf-8", "replace")
    if not 200 <= status < 300:
        raise WorkflowError(step, status, detail, result)
    problem = _problem(detail) if _problem else None
    if problem:
        # a stop of the workflow's own is not about the answer's status
        kind = _VERDICTS.get(problem)
        raise WorkflowError(step, None if kind else status, problem, result, kind)
    if not isinstance(detail, dict):
        detail = {}
    # a number or an object is not an ID any later step could use
    if step in _MAKES_AN_ID and not (isinstance(detail.get("id"), str) and detail["id"]):
        raise WorkflowError(step, status, "the answer has no id", result)
    result.steps_completed.append(step)
    return detail


def _check_exist(ik, result, view_id, values, collections, collection_list, files, file_list):
    """Read the view, the collections and the storages the caller named, so
    that a wrong ID fails here, before the first call that changes anything.

    Only the status is looked at: any 2xx passes. `collection_list` and
    `file_list` name the input lists a failure points into (None: no list)."""
    if values:
        _call(result, CHECK_THE_VIEW_EXISTS, ik.get_view_metadata, view_id)
    for index, id_ in enumerate(collections):
        try:
            _call(result, CHECK_THE_COLLECTION_EXISTS, ik.get_collection, id_)
        except _FAILED as error:
            if collection_list:
                error.file_list, error.file_index = collection_list, index
            raise
    asked = set()  # each storage once, at the first file that names it
    for index, (storage_id, path, *_) in enumerate(files):
        if storage_id in asked:
            continue
        asked.add(storage_id)
        try:
            _call(result, CHECK_THE_STORAGE_EXISTS, ik.get_storage, storage_id)
        except _FAILED as error:
            error.file_list, error.file_index, error.file_path = file_list, index, path
            raise


def _create(ik, result, title, external_id, collection_id, files, view_id, values):
    body = {"title": title, "type": "ASSET"}
    query = {}
    if external_id:
        body["external_id"] = external_id
    if collection_id:
        body["collection_id"] = collection_id
        # without this iconik silently leaves the asset outside the collection
        query["assign_to_collection"] = True
    asset = _call(result, CREATE_THE_ASSET, ik.post_assets, body=_Body(body), **query)
    result.asset_id = asset["id"]

    if files:
        _create_format(ik, result)
    _add_files(ik, result, files)
    # last, after every file: the order the contract fixes for all four libraries
    if values:
        _write_metadata(ik, result, view_id, values)


def _use_format(result, format_):
    result.format_id = format_["id"]
    # some domains answer without a version_id; the format id stands in
    result.version_id = format_.get("version_id") or format_["id"]


def _create_format(ik, result):
    made = _call(
        result,
        CREATE_THE_FORMAT,
        ik.post_asset_formats,
        result.asset_id,
        body=_Body({"name": "ORIGINAL", "status": "ACTIVE"}),
    )
    _use_format(result, made)


def _add_files(ik, result, files, where="files"):
    """One file set and one file record per file, under `result.format_id`."""
    for index, (storage_id, path, directory, name, size, status) in enumerate(files):
        shared = {
            "format_id": result.format_id,
            "version_id": result.version_id,
            "storage_id": storage_id,
        }
        try:
            file_set = _call(
                result,
                CREATE_THE_FILE_SET,
                ik.post_asset_file_sets,
                result.asset_id,
                body=_Body(
                    {
                        "name": name,
                        **shared,
                        "base_dir": directory or "/",
                        "component_ids": [],
                        "status": "ACTIVE",
                    }
                ),
            )
            result.file_set_ids.append(file_set["id"])
            record = _call(
                result,
                CREATE_THE_FILE_RECORD,
                ik.post_asset_files,
                result.asset_id,
                body=_Body(
                    {
                        "name": name,
                        "original_name": name,
                        "directory_path": directory,
                        "file_set_id": file_set["id"],
                        **shared,
                        "size": size,
                        "type": "FILE",
                        "status": status,
                    }
                ),
            )
            result.file_ids.append(record["id"])
        except _FAILED as error:
            # with 25 files, the step name alone does not say which one failed
            error.file_list, error.file_index, error.file_path = where, index, path
            raise


def _write_metadata(ik, result, view_id, values):
    saved = _call(
        result,
        WRITE_THE_METADATA,
        ik.put_asset_metadata,
        result.asset_id,
        view_id,
        body=_Body(
            {
                "metadata_values": {
                    name: {"field_values": [{"value": v} for v in items]}
                    for name, items in values.items()
                }
            }
        ),
    )
    # iconik answers 200 and drops any field the view does not have, so the
    # only sign of a lost value is its name missing from the echo
    # an echo that is not an object (iconik answering 123) saved nothing
    kept = saved.get("metadata_values")
    kept = kept if isinstance(kept, dict) else {}
    result.metadata_not_saved = [name for name in values if name not in kept]
    result.warnings += [
        f'metadata field "{name}" is not in view {view_id} and was not saved'
        for name in result.metadata_not_saved
    ]


def _call_in_clean_up(result, step, method, *args, **kwargs):
    """`_call` for the clean up, where any error that is not an answer counts
    as no answer: the caller needs the original failure, not this one."""
    try:
        return _call(result, step, method, *args, **kwargs)
    except WorkflowError:
        raise
    except Exception as exc:
        raise WorkflowError(step, None, f"{type(exc).__name__}: {exc}", result) from exc


def _objects_problem(answer):
    if not isinstance(answer, dict):
        return "the answer is not an object"
    objects = answer.get("objects")
    if not (isinstance(objects, list) and all(isinstance(o, dict) for o in objects)):
        return "the answer has no list of objects"
    return None


def _purge(ik, asset_id, result, _call=_call, delete_source=False):
    if not delete_source:
        # iconik's purge deletes the real media of every file record the asset
        # still has (tested live 2026-12-09). So the records go first, with the
        # bytes kept, and nothing is purged until iconik lists none of them.
        # Without immediately=True the removal lands seconds later, and a purge
        # sent straight after it still deleted the bytes
        _call(
            result,
            REMOVE_THE_FILE_SETS,
            ik.delete_asset_versions_all_file_sets,
            asset_id,
            keep_source=True,
            immediately=True,
        )
        for round_ in range(1, _CONFIRM_ROUNDS + 1):

            def problem(answer):
                found = _objects_problem(answer)
                if not found and answer["objects"] and round_ == _CONFIRM_ROUNDS:
                    return _STILL_LISTED
                return found

            # the files are only asked for once no file set is listed
            if not any(
                _call(result, CONFIRM_THE_FILE_SETS_ARE_GONE, method, asset_id,
                      _problem=problem, per_page=1)["objects"]
                for method in (ik.get_asset_file_sets, ik.get_asset_files)
            ):
                break
            try:
                time.sleep(_CONFIRM_WAIT)
            except KeyboardInterrupt as exc:
                raise _cancelled(CONFIRM_THE_FILE_SETS_ARE_GONE, result) from exc
    try:
        _call(result, DELETE_THE_ASSET, ik.delete_asset, asset_id)
    except WorkflowError as error:
        # iconik answers 400 to deleting an asset that is already deleted, and
        # only purges a deleted one. Stopping here would make a purge that was
        # interrupted between its two calls impossible to finish
        if error.status != 400:
            raise
    _call(result, PURGE_THE_ASSET, ik.delete_asset_purge, asset_id)


def create_asset(
    ik,
    *,
    title,
    external_id=None,
    collection_id=None,
    files=None,
    metadata=None,
    clean_up_on_failure=False,
):
    """Create an asset with its files and metadata in one call.

    Everything after `ik` is keyword-only. Only `title` is required. For every
    other argument, None is the same as leaving it out.

    ik             the friendly client, `pythonik.friendly.Iconik`
    title          the asset's title. Not empty, sent exactly as given
    external_id    an ID from another system, stored on the asset. "" is the
                   same as leaving it out
    collection_id  put the asset in this collection. "" is the same as leaving
                   it out
    files          a list of dicts, one per file, made in this order:
                     storage_id  the storage the file is on (required)
                     path        where the file is on that storage (required)
                     size        size in bytes, an int from 0 to
                                 9007199254740991 (default 0)
                     status      "CLOSED" (default: the file is complete),
                                 "AWAITED" (it will arrive later), or another
                                 of OPEN, GROWING, FAILED, ARCHIVED, MISSING,
                                 REDISCOVERED, DELETED
                   No files, or an empty list: no format is made.
    metadata       a dict with `view_id` (required) and `values`, a dict of
                   field name to one value or a list of values. A value is a
                   str, an int, a float or a bool. Field names are
                   case-sensitive. With no values, nothing is written.
    clean_up_on_failure
                   True: when a step fails, remove the half-made asset before
                   raising, the way `purge_asset` does by default: its file
                   sets and file records are removed with the media kept, then
                   it is deleted and purged. The clean up never deletes media.
                   Default False: leave the asset in place.

    IDs are strings shaped like a UUID (8-4-4-4-12 hex digits). They are sent
    to iconik in lower case, whatever case you used.

    How a path is split into a directory and a file name:

        "media/2026/a.mov"      directory "media/2026", file "a.mov"
        "/media/2026/a.mov"     the same: leading / and \\ are dropped
        "a.mov"                 the storage root, file "a.mov"
        "D:\\\\Media\\\\a.mov"      directory "D:\\\\Media", file "a.mov" (in Python
                                source, write the backslashes doubled or use
                                a raw string)
        "media/take\\\\1.mov"     directory "media", file "take\\\\1.mov"

    The cut is at the last /. Only a path with no / at all is cut at the last
    backslash. The directory is sent as given: no slash conversion, no
    case change, nothing collapsed. Only the / and backslashes it ends in are
    dropped, because iconik drops them when it stores the directory.

    The steps, in order: check-the-view-exists (when metadata has values),
    check-the-collection-exists (when `collection_id` is given),
    check-the-storage-exists (once per storage the files name),
    create-the-asset, create-the-format (when there are files),
    create-the-file-set and create-the-file-record for each file in turn,
    write-the-metadata last.

    The three checks are reads, made before anything is made. A view,
    collection or storage that does not exist fails its check with status
    404: nothing was made, and the error's `.safe_to_run_again` is True. For
    a storage, `.file_index` is the first file that names it. Only the status
    of the answer counts: a deleted collection or an inactive storage passes.
    The checks need permission to read views, collections and storages.

    Returns a `Result`. A metadata field that the view does not have is not
    saved by iconik and does not fail the call: each one gets a line in
    `Result.warnings`.

    Raises `InputError` before any call when an argument is wrong: nothing was
    made. Raises `WorkflowError` at the first step that fails. Everything made
    so far is then left in iconik and listed in the error's `.result`, unless
    `clean_up_on_failure` is true: then the asset is deleted and purged and the
    error's `.cleaned_up` is True. When the clean up cannot first remove the
    file records with the media kept, it stops there: the asset is left in
    place, `.cleaned_up` is False and a warning says where it stopped. When
    create-the-asset gets no answer at all, the asset may exist in iconik without its ID being
    known: `.result.asset_id` is then None and nothing can be cleaned up.

    Not done: no bytes are uploaded, and neither the asset nor a file is
    checked for already existing. Calling this twice makes two assets.
    """
    _friendly(ik)
    _string("title", title)
    if not title.strip(_BLANK):
        _refuse("title", "must not be empty")
    if external_id is not None and not isinstance(external_id, str):
        _refuse("external_id", "must be a string")
    if collection_id is not None and collection_id != "":
        collection_id = _uuid("collection_id", collection_id)
    files = _checked_files(files)
    view_id, values = _checked_metadata(metadata)
    if clean_up_on_failure is None:
        clean_up_on_failure = False
    # "no" is truthy: a string here would delete what the caller meant to keep
    if not isinstance(clean_up_on_failure, bool):
        _refuse("clean_up_on_failure", "must be a boolean")

    result = Result()
    # outside the try: nothing is made yet, so a failed check has nothing to
    # clean up and the same call is safe to make again
    _check_exist(ik, result, view_id, values, [collection_id] if collection_id else [], None,
                 files, "files")
    try:
        _create(ik, result, title, external_id, collection_id, files, view_id, values)
    except _FAILED as error:
        cancel = None
        if clean_up_on_failure and result.asset_id:
            try:
                _purge(ik, result.asset_id, result, _call_in_clean_up)
                error.cleaned_up = True
            except _FAILED as cleanup:
                # the caller needs the original failure; this one is a footnote
                error.clean_up_stopped_at = cleanup.step
                cancel = cleanup if isinstance(cleanup, WorkflowCancelled) else None
                result.warnings.append(
                    f"clean up failed at {cleanup.step}"
                    + (
                        f" with status {cleanup.status}"
                        if cleanup.status is not None
                        else " with no answer from iconik"
                        if cleanup.kind == _NO_ANSWER
                        else f": {cleanup.kind}"
                    )
                )
        # the same call makes a second asset, unless this one is gone or iconik
        # said that it never made it
        error.safe_to_run_again = error.cleaned_up or (
            not result.asset_id and error.kind == _REFUSED
        )
        # Ctrl-C during the clean up of a step that failed: it must still
        # reach the caller as an interrupt, with the failure as its cause
        if cancel and not isinstance(error, WorkflowCancelled):
            cancel.clean_up_stopped_at = cancel.step
            cancel.safe_to_run_again = error.safe_to_run_again
            raise cancel from error
        raise
    return result


def purge_asset(ik, asset_id, *, delete_source=False):
    """Remove an asset and its records from iconik. The media is kept.

    iconik's purge deletes the real media of every file record the asset has,
    within about 30 seconds, also media that a file record was only registered
    against (tested live 2026-12-09). So by default this takes four steps:

    1. remove-the-file-sets: remove the asset's file sets and file records
       with the bytes kept
    2. confirm-the-file-sets-are-gone: ask iconik until it lists no file set
       and no file, at most 30 times, 2 seconds apart
    3. delete-the-asset
    4. purge-the-asset

    When step 1 or 2 fails, the asset is neither deleted nor purged. File
    records that are still listed after the last time raise `WorkflowError`
    at "confirm-the-file-sets-are-gone" with the detail "the file records are
    still listed, so the asset was not purged and its media is untouched".

    WARNING: `delete_source=True` deletes the media. Steps 1 and 2 are skipped,
    and iconik's purge deletes the real media of every file record the asset
    has.

    iconik removes the asset's parts over a few seconds, so they disappear
    shortly after this returns. An asset that is already deleted is still
    purged: iconik answers 400 to the delete, and the purge goes ahead.
    "delete-the-asset" is then not in `steps_completed`. With
    `delete_source=True`, an asset that does not exist, or was already
    purged, raises `WorkflowError` at "delete-the-asset" with status 404. By
    default it fails there too, with steps 1 and 2 completed: iconik answers
    2xx to "remove-the-file-sets" and lists nothing for an asset that does not
    exist, is already deleted, or has no file sets (tested live 2026-12-09).

    Returns a `Result` with `asset_id` and `steps_completed`. Raises
    `InputError` when `asset_id` is not a UUID string or `delete_source` is
    not a bool, before any call.
    """
    _friendly(ik)
    asset_id = _uuid("asset_id", asset_id)
    if delete_source is None:
        delete_source = False
    # "no" is truthy: a string here would delete the media the caller meant to keep
    if not isinstance(delete_source, bool):
        _refuse("delete_source", "must be a boolean")
    result = Result(asset_id=asset_id)
    _purge(ik, asset_id, result, delete_source=delete_source)
    return result


def _not_an_object(answer):
    return None if isinstance(answer, dict) else "the answer is not an object"


def _read_list(result, step, method, asset_id, page_size):
    """Every object of one of an asset's lists, following the pages to the end."""
    out, ends, query = [], set(), {"per_page": page_size}

    def problem(answer):
        found = _objects_problem(answer)
        if found or not answer["objects"]:
            return found
        # the answer says nothing about a next page, so the last id is all
        # there is to go on: without one, or with one that already ended a
        # page, asking again would loop for ever or skip objects
        last = answer["objects"][-1].get("id")
        if not (isinstance(last, str) and last):
            return "the answer's last object has no id"
        if last in ends:
            return f"the answer repeats the page that ends with {last}"
        return None

    while True:
        page = _call(result, step, method, asset_id, _problem=problem, **query)["objects"]
        # only an empty page ends a list. A short page does not: iconik cuts
        # pages to its own cap without saying so, and that cap may be below
        # page_size
        if not page:
            return out
        out += page
        ends.add(page[-1]["id"])
        query["last_id"] = page[-1]["id"]


def _id(thing):
    return thing["id"] if isinstance(thing.get("id"), str) else "unknown"


def _attach(result, children, parents, key, into, spare, warning):
    """Put each child in the `into` list of the parent its `key` names, or in
    `spare` with a warning when no parent read has that id."""
    by_id = {}
    for parent in parents:
        if isinstance(parent.get("id"), str):
            by_id.setdefault(parent["id"], parent)
    for child in children:
        parent = by_id.get(child.get(key)) if isinstance(child.get(key), str) else None
        if parent is None:
            spare.append(child)
            result.warnings.append(warning.format(_id(child)))
        else:
            parent[into].append(child)


def read_asset(ik, asset_id, *, metadata_view_id=None, include=(), page_size=100):
    """Read all of an asset in one call: everything `create_asset` makes.

    ik                the friendly client, `pythonik.friendly.Iconik`
    asset_id          the asset to read
    metadata_view_id  read the metadata through this view: the fields of the
                      view, with their values. Left out (None or ""): every
                      value stored on the asset, whatever view wrote it
    include           a list of extras to read as well: "proxies",
                      "keyframes". Each at most once
    page_size         how many objects to ask iconik for at a time, 1 to 100
                      (default 100, the most iconik gives). Every list is
                      read until iconik answers an empty page, whatever the
                      size, so each list costs one call more than it has pages

    The steps, in order, all of them reads: read-the-asset, read-the-formats,
    read-the-file-sets, read-the-files, read-the-storages (once per storage),
    read-the-metadata or read-the-metadata-by-view, then read-the-proxies and
    read-the-keyframes when asked for.

    Returns a `ReadResult`. The objects are what iconik answered, with every
    field it sent, grouped: each format holds its `file_sets`, each file set
    its `files`. Every list is in the order iconik answered, with nothing
    removed.

    Not a failure:

    * a deleted asset. It is returned like any other, with the asset's
      `status` "DELETED". Its parts are still there until it is purged
    * an asset with no metadata: `metadata` is {}. With `metadata_view_id`
      iconik gives the same 404 for "no metadata" and for "no such view", so
      `metadata` is {} and a warning says so
    * a storage that no longer exists: it is left out of `storages` and gets
      the warning `storage <id> does not exist`
    * a file set whose format, or a file whose file set, was not read: it
      goes to `unattached_file_sets` or `unattached_files`, with a warning

    Raises `InputError` before any call when an argument is wrong. Raises
    `WorkflowError` at the first step that fails; `.result` holds what was
    read before it. An asset that does not exist fails read-the-asset with
    status 404. Nothing is ever changed in iconik, and no request is resent.

    Only the asset's current version is read: iconik lists the formats, file
    sets and files of that version only.
    """
    _friendly(ik)
    asset_id = _uuid("asset_id", asset_id)
    view_id = None
    if metadata_view_id is not None and metadata_view_id != "":
        view_id = _uuid("metadata_view_id", metadata_view_id)
    if include is None:
        include = ()
    if not isinstance(include, (list, tuple)):
        _refuse("include", "must be a list")
    for index, item in enumerate(include):
        if not isinstance(item, str) or item not in _INCLUDES:
            _refuse(f"include[{index}]", f"must be one of {', '.join(_INCLUDES)}")
        if item in include[:index]:
            _refuse(f"include[{index}]", f'"{item}" is listed twice')
    page_size = _checked_page_size(page_size)

    result = ReadResult()
    result.asset = _call(
        result,
        READ_THE_ASSET,
        ik.get_asset,
        asset_id,
        _problem=_not_an_object,
        include_collections=True,
    )
    collections = result.asset.get("in_collections")
    result.collection_ids = list(collections) if isinstance(collections, list) else []

    # a list is added to the result only when all of its pages were read
    formats = _read_list(result, READ_THE_FORMATS, ik.get_asset_formats, asset_id, page_size)
    for format_ in formats:
        format_["file_sets"] = []
    result.formats = formats

    file_sets = _read_list(result, READ_THE_FILE_SETS, ik.get_asset_file_sets, asset_id, page_size)
    for file_set in file_sets:
        file_set["files"] = []
    _attach(
        result,
        file_sets,
        formats,
        "format_id",
        "file_sets",
        result.unattached_file_sets,
        "file set {} is not in any format that was read",
    )

    files = _read_list(result, READ_THE_FILES, ik.get_asset_files, asset_id, page_size)
    _attach(
        result,
        files,
        file_sets,
        "file_set_id",
        "files",
        result.unattached_files,
        "file {} is not in any file set that was read",
    )

    asked = set()  # each storage is read once, the missing ones too
    for thing in file_sets + files:
        storage_id = thing.get("storage_id")
        if not (isinstance(storage_id, str) and storage_id) or storage_id in asked:
            continue
        asked.add(storage_id)
        try:
            result.storages[storage_id] = _call(
                result, READ_THE_STORAGES, ik.get_storage, storage_id, _problem=_not_an_object
            )
        except WorkflowError as error:
            # seen on a real asset: a file set that points at a deleted storage
            if error.status != 404:
                raise
            result.warnings.append(f"storage {storage_id} does not exist")

    # iconik answers 404 for an asset that has no metadata at all, and the
    # asset is known to exist by now
    try:
        if view_id:
            answer = _call(
                result,
                READ_THE_METADATA_BY_VIEW,
                ik.get_asset_metadata,
                asset_id,
                view_id,
                _problem=_not_an_object,
            )
            values = answer.get("metadata_values")
            result.metadata = values if isinstance(values, dict) else {}
        else:
            result.metadata = _call(
                result,
                READ_THE_METADATA,
                ik.get_object_metadata_direct,
                "assets",
                asset_id,
                _problem=_not_an_object,
            )
    except WorkflowError as error:
        if error.status != 404:
            raise
        result.metadata = {}
        if view_id:
            result.warnings.append(
                f"metadata view {view_id} answered 404: "
                "the asset has no metadata, or the view does not exist"
            )

    if "proxies" in include:
        result.proxies = _read_list(
            result, READ_THE_PROXIES, ik.get_asset_proxies, asset_id, page_size
        )
    if "keyframes" in include:
        result.keyframes = _read_list(
            result, READ_THE_KEYFRAMES, ik.get_asset_keyframes, asset_id, page_size
        )
    return result


def find_asset(ik, *, storage_id, path, page_size=100):
    """Find the file records at one path on a storage, and so their assets.

    This is the "does this file already have an asset" check to make before
    `create_asset`, which never looks.

    ik          the friendly client, `pythonik.friendly.Iconik`
    storage_id  the storage the file is on
    path        where the file is on that storage. It is split into a
                directory and a file name exactly as `create_asset` splits a
                file's path, and the same paths are refused
    page_size   how many file records to ask iconik for at a time, 1 to 100
                (default 100). Every page is read whatever the size

    Returns a `FindResult`. `matches` has one dict per file record found, with
    `asset_id`, `file_id`, `file_set_id`, `format_id` and `status`, in the
    order iconik gave them. No file record at the path is not an error:
    `matches` is then empty.

    The match is exact. A different letter case finds nothing, and
    "media/a.mov" does not find a record stored as "media\\a.mov": write the
    path the way that storage stores it. A * or ? in the file name stands for
    itself, never for a wildcard. A file record made a moment ago may not be
    found for a second or so.

    What is found is what iconik has, deleted things included. A file record
    with status "DELETED" is a match. So is the file record of a deleted
    asset, for as long as the asset is not purged, and its `status` does not
    say that the asset is deleted: use `read_asset` to see that. The same path
    registered twice gives two matches.

    Raises `InputError` before any call when an argument is wrong, and
    `WorkflowError` when iconik refuses the step or does not answer. A storage
    that does not exist fails with status 404.
    """
    _friendly(ik)
    storage_id = _uuid("storage_id", storage_id)
    directory, name = _checked_path("path", path)
    page_size = _checked_page_size(page_size)

    def problem(answer):
        found = _objects_problem(answer)
        if found:
            return found
        # 2.0 is a whole number: JavaScript cannot tell it from 2. The range
        # test is also false for infinity (1e400) and not-a-number
        pages = answer.get("pages")
        if (
            isinstance(pages, bool)
            or not isinstance(pages, (int, float))
            or not (0 <= pages <= _MAX_SIZE and pages == pages // 1)
        ):
            return "the answer has no pages count"
        return None

    # iconik's name filter reads * and ? as wildcards and \\ as an escape
    # (tested live 2026-12-08); its directory_path filter is exact as it is
    wanted = re.sub(r"([\\*?])", r"\\\1", name)
    result, records, page = FindResult(), [], 1
    while True:
        answer = _call(
            result,
            FIND_THE_FILE_RECORDS,
            ik.get_storage_files,
            storage_id,
            _problem=problem,
            directory_path=directory,
            name=wanted,
            per_page=page_size,
            page=page,
        )
        records += answer["objects"]
        # an empty page ends it too, whatever the count claims
        if not answer["objects"] or page >= answer["pages"]:
            break
        page += 1
    def text(value):
        return value if isinstance(value, str) and value else None

    result.matches = [
        {
            "asset_id": text(record.get("asset_id")),
            "file_id": text(record.get("id")),
            "file_set_id": text(record.get("file_set_id")),
            "format_id": text(record.get("format_id")),
            "status": text(record.get("status")),
        }
        for record in records
    ]
    return result


def _text(where, value):
    """An optional string: None when it is left out (None or "")."""
    if value is None or value == "":
        return None
    if not isinstance(value, str):
        _refuse(where, "must be a string")
    return value


def _part(where, value, fields):
    if value is None:
        return {}
    if not isinstance(value, dict):
        _refuse(where, "must be an object")
    _known(f"{where}.", value, fields)
    return value


def _checked_ids(where, value, taken=(), taken_by=None):
    """A list of IDs in lower case, none of them twice and none in `taken`."""
    out = []
    for index, item in enumerate(_list(where, value)):
        id_ = _uuid(f"{where}[{index}]", item)
        if id_ in out:
            _refuse(f"{where}[{index}]", f'"{item}" is listed twice')
        if id_ in taken:
            _refuse(f"{where}[{index}]", f'"{item}" is also in {taken_by}')
        out.append(id_)
    return out


def _string_changes(at, entry, fields):
    return {f: v for f in fields if (v := _text(f"{at}.{f}", entry.get(f))) is not None}


def _file_changes(at, entry, fields):
    body = {}
    status, size, path = (entry.get(f) for f in fields)
    if status is not None and status != "":
        _checked_status(f"{at}.status", status)
        body["status"] = status
    if size is not None:
        _checked_size(f"{at}.size", size)
        body["size"] = size
    if path is not None and path != "":
        directory, name = _checked_path(f"{at}.path", path)
        body.update(directory_path=directory, name=name, original_name=name)
    return body


def _checked_changes(where, value, fields, body_of=_string_changes):
    """`[{id, ...fields}]` as a list of (id, the PATCH body for it)."""
    out = []
    for index, entry in enumerate(_list(where, value)):
        at = f"{where}[{index}]"
        if not isinstance(entry, dict):
            _refuse(at, "must be an object")
        _known(f"{at}.", entry, ("id", *fields))
        id_ = _uuid(f"{at}.id", entry.get("id"))
        if any(id_ == earlier for earlier, _ in out):
            _refuse(f"{at}.id", f'"{entry["id"]}" is listed twice')
        body = body_of(at, entry, fields)
        if not body:
            _refuse(at, "has nothing to change")
        out.append((id_, body))
    return out


def _each(where, items, do):
    """`do(item)` for each item; a failed step reports the item's position in `where`."""
    for index, item in enumerate(items):
        try:
            do(item)
        except _FAILED as error:
            error.file_list, error.file_index = where, index
            raise


def _live_asset_problem(answer):
    if not isinstance(answer, dict):
        return "the answer is not an object"
    # iconik answers 200 to changes of a deleted asset (tested live 2026-12-09)
    return _DELETED if answer.get("status") == "DELETED" else None


def update_asset(
    ik,
    asset_id,
    *,
    title=None,
    external_id=None,
    metadata=None,
    collections=None,
    formats=None,
    file_sets=None,
    files=None,
    delete_source=False,
):
    """Change an existing asset and any of its parts in one call.

    Only what you give is touched. Only `asset_id` is required, and at least
    one thing to change must be given. Every ID you give is sent in lower
    case; an ID iconik answers is used exactly as answered.

    What is the same as leaving something out: None for any argument but
    `asset_id`; "" for `title`, `external_id` and the `name`, `base_dir`,
    `status` and `path` of an entry; {} for `collections`, `formats`,
    `file_sets` and `files`; [] for an `add`, `change` or `remove` list; and
    `metadata` whose `values` is missing, None or {}. Nothing else is:
    `metadata` must always have a valid `view_id` (so `metadata={}` raises
    `InputError`), a `size` of 0 is a value and is sent, and `delete_source`
    must be a bool or None.

    ik           the friendly client, `pythonik.friendly.Iconik`
    asset_id     the asset to change
    title        a new title. Not only whitespace
    external_id  a new ID from another system, sent as given, also when
                 it is only spaces. It cannot be emptied here
    metadata     `{"view_id": ..., "values": {...}}`, as `create_asset` takes
                 it. iconik merges by field: only the fields given change. A
                 field given as an empty list is cleared
    collections  `{"add": [collection IDs], "remove": [collection IDs]}`.
                 Adding to a collection the asset is already in is harmless.
                 Removing from one it is not in, or from one that does not
                 exist, is a warning, not a failure
    formats      `{"change": [{"id": format ID, "name": new name}]}`
    file_sets    `{"change": [{"id": file set ID, "name": ..., "base_dir":
                 ...}], "remove": [file set IDs]}`. A removed file set goes
                 with its file records; the media is kept. One that is not
                 on the asset is a warning, not a failure
    files        `{"add": [...], "change": [...], "remove": [file record IDs]}`
                   add     the dicts `create_asset` takes in `files`. Each gets
                           a new file set and file record under the asset's
                           format named ORIGINAL, which is made when the asset
                           has none that is not deleted
                   change  `{"id": file record ID, "status": ..., "size": ...,
                           "path": ...}`. A path is split as `create_asset`
                           splits it; the file set is not touched
                   remove  removes the file record only: never the media, and
                           the file set stays (tested live 2026-12-10). To
                           remove a file with its file set, use
                           `file_sets["remove"]`. A file record that is not
                           on the asset is a warning, not a failure
    delete_source
                 WARNING: True deletes the media of every file set in
                 `file_sets["remove"]`: each is deleted and then purged.
                 Default False: the media is kept. Nothing else is affected

    An entry of a `change` list needs its `id` and at least one other key. An
    ID may be in a list once, and not in both `change` and `remove` (or `add`
    and `remove`) of the same part.

    The steps, in order: read-the-asset, check-the-view-exists,
    check-the-collection-exists (once per collection in `collections["add"]`),
    check-the-storage-exists (once per storage `files["add"]` names),
    change-the-asset, change-the-format,
    change-the-file-set, change-the-file-record, read-the-formats (and
    create-the-format when needed), create-the-file-set and
    create-the-file-record for each added file, remove-the-file-record,
    remove-the-file-set (and purge-the-file-set with `delete_source=True`),
    write-the-metadata, add-to-collection, remove-from-collection. A step
    runs once per entry, and only when there is something for it to do.

    The three checks are reads, made before the first change: a view, a
    collection to add to or a storage that does not exist fails its check
    with status 404 and nothing is changed. `.file_list` and `.file_index`
    name the entry of `collections.add`, or the first entry of `files.add`
    that names the storage. Only the status of the answer counts: a deleted
    collection or an inactive storage passes. The collections in
    `collections["remove"]` are not checked. The checks need permission to
    read views, collections and storages.

    Returns a `Result`: `asset_id`, the `format_id` and `version_id` the added
    files were put under, `file_set_ids` and `file_ids` of the added files,
    `warnings` and `steps_completed`.

    Raises `InputError` before any call when an argument is wrong. Raises
    `WorkflowError` at the first step that fails. Nothing is undone:
    `.result.steps_completed` lists every call that succeeded, `.file_list`
    names the list the failed step was working through and `.file_index` the
    position in it. An asset that does not exist fails read-the-asset with
    status 404. A deleted asset fails read-the-asset with the kind
    "asset-is-deleted" and the detail "the asset is deleted", and nothing is changed: iconik itself would
    accept the changes. The asset is checked once: one deleted after that
    read is still changed.

    A file record or file set to remove that iconik answers 404 for is not a
    failure: the call is left out of `steps_completed`, a line such as
    "file set <id> is not on the asset, so there was nothing to remove" goes
    into `warnings`, and the update carries on. With `delete_source=True` that
    file set is not purged. iconik answers the same 404 for one that is
    already gone and for one that belongs to another asset (which it leaves
    untouched), so the warning cannot say which. A 404 from purge-the-file-set
    is a failure.

    So a failed update can be run again, with one caveat: entries of
    `files["add"]` that already succeeded would be added a second time, so
    take those out first (`.result.file_ids` has one ID per entry that
    completed). Removals that already succeeded give a warning the second
    time.

    Not done: formats are not removed or made (other than ORIGINAL for added
    files), no bytes are moved or uploaded, and nothing is resent.
    """
    _friendly(ik)
    asset_id = _uuid("asset_id", asset_id)
    title = _text("title", title)
    if title is not None and not title.strip(_BLANK):
        _refuse("title", "must not be empty")
    asset_changes = {"title": title, "external_id": _text("external_id", external_id)}
    asset_changes = {k: v for k, v in asset_changes.items() if v is not None}
    view_id, values = _checked_metadata(metadata)
    part = _part("collections", collections, ("add", "remove"))
    joined = _checked_ids("collections.add", part.get("add"))
    left = _checked_ids("collections.remove", part.get("remove"), joined, "collections.add")
    part = _part("formats", formats, ("change",))
    format_changes = _checked_changes("formats.change", part.get("change"), ("name",))
    part = _part("file_sets", file_sets, ("change", "remove"))
    file_set_changes = _checked_changes(
        "file_sets.change", part.get("change"), ("name", "base_dir")
    )
    file_sets_removed = _checked_ids(
        "file_sets.remove", part.get("remove"), [i for i, _ in file_set_changes], "file_sets.change"
    )
    part = _part("files", files, ("add", "change", "remove"))
    added = _checked_files(part.get("add"), "files.add")
    file_changes = _checked_changes(
        "files.change", part.get("change"), ("status", "size", "path"), _file_changes
    )
    files_removed = _checked_ids(
        "files.remove", part.get("remove"), [i for i, _ in file_changes], "files.change"
    )
    if delete_source is None:
        delete_source = False
    # "no" is truthy: a string here would delete the media the caller meant to keep
    if not isinstance(delete_source, bool):
        _refuse("delete_source", "must be a boolean")
    if not (asset_changes or values or joined or left or format_changes or file_set_changes
            or file_sets_removed or added or file_changes or files_removed):
        # the one refusal that is about no single input; it is filed under the
        # only input that must be there
        raise InputError(
            "asset_id",
            "nothing to update: give at least one of title, external_id, metadata, "
            "collections, formats, file_sets, files",
        )

    result = Result(asset_id=asset_id)

    def call(step, method, *args, **kwargs):
        return _call(result, step, method, *args, **kwargs)

    def removed(warning, step, method, *args, **kwargs):
        """Whether the removal was made. A 404 is a warning: the thing is
        already gone, which is what was asked for, so a half-finished update
        can be run again. iconik answers the same 404 for an ID that belongs
        to another asset, and leaves that asset alone (tested live 2026-12-09)."""
        try:
            call(step, method, *args, **kwargs)
        except WorkflowError as error:
            if error.status != 404:
                raise
            result.warnings.append(f"{warning}, so there was nothing to remove")
            return False
        return True

    def remove_file_set(id_):
        flags = {} if delete_source else {"keep_source": True, "immediately": True}
        # nothing was deleted on a 404, so there is nothing to purge
        if removed(f"file set {id_} is not on the asset", REMOVE_THE_FILE_SET,
                   ik.delete_asset_file_set, asset_id, id_, **flags) and delete_source:
            call(PURGE_THE_FILE_SET, ik.delete_asset_file_set_purge, asset_id, id_)

    try:
        call(READ_THE_ASSET, ik.get_asset, asset_id, _problem=_live_asset_problem)
        _check_exist(ik, result, view_id, values, joined, "collections.add", added, "files.add")
        if asset_changes:
            call(CHANGE_THE_ASSET, ik.patch_asset, asset_id, body=_Body(asset_changes))
        for where, step, method, changes in (
            ("formats.change", CHANGE_THE_FORMAT, ik.patch_asset_format, format_changes),
            ("file_sets.change", CHANGE_THE_FILE_SET, ik.patch_asset_file_set, file_set_changes),
            ("files.change", CHANGE_THE_FILE_RECORD, ik.patch_asset_file, file_changes),
        ):
            _each(where, changes,
                  lambda change: call(step, method, asset_id, change[0], body=_Body(change[1])))
        if added:
            listed = _read_list(
                result, READ_THE_FORMATS, ik.get_asset_formats, asset_id, _MAX_PAGE_SIZE
            )
            original = next(
                (f for f in listed if f.get("name") == "ORIGINAL" and f.get("status") != "DELETED"
                 and isinstance(f.get("id"), str) and f["id"]),
                None,
            )
            if original:
                # an ID iconik answered is used exactly as answered. Only a
                # string can be a version_id; create_asset's own reading of a
                # format it made (_use_format) is released and left as it is
                version = original.get("version_id")
                result.format_id = original["id"]
                result.version_id = (
                    version if isinstance(version, str) and version else original["id"]
                )
            else:
                _create_format(ik, result)
            _add_files(ik, result, added, "files.add")
        _each("files.remove", files_removed,
              lambda id_: removed(f"file record {id_} is not on the asset",
                                  REMOVE_THE_FILE_RECORD, ik.delete_asset_file, asset_id, id_))
        _each("file_sets.remove", file_sets_removed, remove_file_set)
        if values:
            _write_metadata(ik, result, view_id, values)
        _each("collections.add", joined,
              lambda id_: call(ADD_TO_COLLECTION, ik.post_collection_contents, id_,
                               body=_Body({"object_id": asset_id, "object_type": "assets"})))
        _each("collections.remove", left,
              lambda id_: removed(f"the asset is not in collection {id_}", REMOVE_FROM_COLLECTION,
                                  ik.delete_collection_contents_object, id_, "assets", asset_id))
    except _FAILED as error:
        error.updating = True
        # the same call would make again every file set made for files.add, and
        # one whose create was not plainly refused may have been made. A format
        # is no such thing: the next run finds it
        error.safe_to_run_again = not (
            result.file_set_ids
            or (error.step == CREATE_THE_FILE_SET and error.kind != _REFUSED)
        )
        raise
    return result


def publish_asset(
    ik,
    *,
    asset_id=None,
    title=None,
    external_id=None,
    collection_id=None,
    files=None,
    metadata=None,
    clean_up_on_failure=False,
):
    """Create the asset when it does not exist yet, update it when it does.

    Takes what `create_asset` takes, plus `asset_id`, and can be run again
    with the same arguments without making a second asset or registering a
    file twice. Everything after `ik` is keyword-only.

    Which asset, if any, is updated:

    1. `asset_id` is given: that asset. The files are still looked up first.
       A file that has a file record on another asset and none on this one:
       `WorkflowError` at "find-the-file-records" with the kind
       "files-on-another-asset", the other asset IDs in `.asset_ids` and the
       detail "the files are already on another asset: <those IDs>", and
       nothing is changed. Two assets must not point at the
       same media: iconik's purge of one deletes the media under the other.
    2. Otherwise each file is looked up by storage and path, exactly as
       `find_asset` does it. No file record anywhere: a new asset is made, as
       `create_asset` makes it. File records on one asset: that asset is
       updated. File records on more than one asset: `WorkflowError` at
       "find-the-file-records" with the kind "files-on-several-assets", the
       asset IDs in `.asset_ids` and the detail "the files are on more than
       one asset: <those IDs>", and nothing is changed.
    3. No `asset_id` and no files: a new asset is made. An asset cannot be
       recognised without files or an `asset_id`, so calling this twice that
       way makes two assets.

    ik             the friendly client, `pythonik.friendly.Iconik`
    asset_id       the asset to update. None or "": find it by its files
    title          required unless `asset_id` is given. On an update it
                   replaces the asset's title
    external_id    as in `create_asset`. On an update it replaces the asset's
    collection_id  put the asset in this collection. On an update the asset is
                   added to it; it is never taken out of another
    files          as in `create_asset`. On an update, only the files that
                   have no file record on the asset yet are added; the others
                   are left exactly as they are (size and status included)
    metadata       as in `create_asset`. On an update iconik merges by field
    clean_up_on_failure
                   as in `create_asset`, and only when a new asset was being
                   made. An update never cleans up or deletes anything

    The steps: find-the-file-records for each file, then those of
    `create_asset`, or those of `update_asset`: read-the-asset, the checks
    (check-the-view-exists, check-the-collection-exists,
    check-the-storage-exists for the storages of the missing files),
    change-the-asset, read-the-formats (and create-the-format when needed),
    create-the-file-set and create-the-file-record for each missing file,
    write-the-metadata, add-to-collection. When there is nothing to change,
    only read-the-asset runs, and that is a success.

    Returns a `PublishResult`: a `Result` whose `action` is "created" or
    "updated". Either way `file_set_ids` and `file_ids` have one entry per
    file, in the order of `files`.

    Raises `InputError` before any call when an argument is wrong, with the
    messages of `create_asset`. Raises `WorkflowError` at the first step that
    fails. `.file_index` is always a position in `files`, also when the step
    was adding a file to an existing asset. An asset that is deleted but not
    purged still owns its file records, so its files find it, and the update
    fails at read-the-asset with "the asset is deleted": purge it or restore
    it, then publish again.

    A failed publish can be run again when `.safe_to_run_again` is True. On
    an update that is always, except when a file set was left without its
    file record (`.result.file_set_ids` is longer than `.result.file_ids`,
    or create-the-file-set or create-the-file-record got no usable answer):
    the next run cannot find that file and makes its file set again. A file
    that was added in full is found by the next run and not added twice.

    Not done: nothing is ever removed, and no media is touched. The path
    match is exact (letter case and slash style), as in `find_asset`. Two
    publishes of a new file running at the same time can both find nothing
    and both make an asset.
    """
    _friendly(ik)
    target = None if asset_id is None or asset_id == "" else _uuid("asset_id", asset_id)
    if target and title == "":
        title = None  # as in update_asset
    if title is not None or not target:  # a new asset needs a title
        _string("title", title)
        if not title.strip(_BLANK):
            _refuse("title", "must not be empty")
    external_id = _text("external_id", external_id)
    collection_id = _uuid("collection_id", collection_id) if collection_id not in (None, "") else None
    paths = _checked_files(files)
    values = _checked_metadata(metadata)[1]
    if clean_up_on_failure is None:
        clean_up_on_failure = False
    if not isinstance(clean_up_on_failure, bool):
        _refuse("clean_up_on_failure", "must be a boolean")
    # create_asset and update_asset check their inputs again; nothing above is redone by hand

    result = PublishResult(asset_id=target)
    matches = []  # per file: the file records at its path that name an asset
    for index, (storage_id, path, *_) in enumerate(paths):
        try:
            found = find_asset(ik, storage_id=storage_id, path=path)
        except _FAILED as error:
            result.steps_completed += error.result.steps_completed
            error.result, error.file_list, error.file_index, error.file_path = (
                result, "files", index, path)
            raise
        result.steps_completed += found.steps_completed
        # only an ID update_asset can take counts
        matches.append([m for m in found.matches
                        if m["asset_id"] and _UUID.fullmatch(m["asset_id"])])
    # update_asset sends IDs in lower case
    owners = [{m["asset_id"].lower() for m in records} for records in matches]

    def stop(kind, text, assets):
        error = WorkflowError(FIND_THE_FILE_RECORDS, None, text + ", ".join(assets), result, kind)
        error.asset_ids = assets
        return error

    if target is None:
        assets = sorted(set().union(*owners))
        if len(assets) > 1:
            raise stop("files-on-several-assets", _SEVERAL_ASSETS, assets)
        target = assets[0] if assets else None
    else:
        # a file must not be registered on a second asset: iconik's purge of
        # one asset deletes the media under the other. A file that is on the
        # asset given as well is already there, and is left alone
        others = sorted(set().union(*(on for on in owners if on and target not in on)))
        if others:
            raise stop("files-on-another-asset", _ANOTHER_ASSET, others)

    # per file: its first file record on the asset, in iconik's order, or None
    mine = [next((m for m in records if m["asset_id"].lower() == target), None)
            for records in matches]

    def lined_up(key, new):
        """One ID per file, in the order of `files`: the one already on the
        asset, or the next new one. Stops at the first file that has neither."""
        out, new = [], list(new)
        for on in mine:
            if not on and not new:
                break
            # a file record iconik answered without the ID keeps its place
            out.append((on[key] or "") if on else new.pop(0))
        return out

    def take(done):
        vars(result).update(
            {**vars(done), "steps_completed": result.steps_completed + done.steps_completed})
        if target:
            result.file_ids = lined_up("file_id", done.file_ids)
            # both lists stop at the file that failed; only its own file set,
            # when that was made, comes after the last file record
            half = len(done.file_set_ids) > len(done.file_ids)
            result.file_set_ids = lined_up("file_set_id", done.file_set_ids)[
                : len(result.file_ids) + half
            ]
            if result.format_id is None:  # no file was added
                result.format_id = next((m["format_id"] for m in mine if m), None)

    result.action = "updated" if target else "created"
    missing = [index for index, on in enumerate(mine) if not on]
    try:
        if not target:
            done = create_asset(
                ik, title=title, external_id=external_id, collection_id=collection_id,
                files=files, metadata=metadata, clean_up_on_failure=clean_up_on_failure)
        elif title or external_id or values or collection_id or missing:
            done = update_asset(
                ik, target, title=title, external_id=external_id, metadata=metadata,
                collections={"add": [collection_id]} if collection_id else None,
                files={"add": [files[index] for index in missing]})
        else:
            # nothing to change is a success here, but a missing or deleted
            # asset must still fail, so the asset is read as update_asset reads it
            done = Result(asset_id=target)
            _call(done, READ_THE_ASSET, ik.get_asset, target, _problem=_live_asset_problem)
    except _FAILED as error:
        take(error.result)
        error.result, error.updating = result, bool(target)
        if target:
            # unlike update_asset, the next run finds every file whose file
            # record was made and does not add it again. Only a file set
            # without its file record is made a second time: the lookup
            # searches file records
            error.safe_to_run_again = not (
                len(result.file_set_ids) > len(result.file_ids)
                or (error.step in (CREATE_THE_FILE_SET, CREATE_THE_FILE_RECORD)
                    and error.kind != _REFUSED)
            )
        if error.file_list == "files.add":
            error.file_list, error.file_index = "files", missing[error.file_index]
        elif error.file_list != "files":  # collection_id is not a list
            error.file_list = error.file_index = None
        raise
    take(done)
    return result

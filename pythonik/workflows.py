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
    workflows.purge_asset(ik, made.asset_id)

`create_asset` makes an asset with its format, file sets, file records and
metadata. `purge_asset` removes an asset and its records from iconik and keeps
its media on storage, unless it is called with `delete_source=True`.
`read_asset` reads all of an asset back: the asset, its formats, file sets,
files, storages and metadata. `find_asset` looks up the file records at one
path on a storage, which answers "does this file already have an asset".
All four take the friendly client, `pythonik.friendly.Iconik`. The first two
return a `Result`, the others a `ReadResult` and a `FindResult`.

Two things can go wrong, and they are different errors:

* `InputError` (a `ValueError`): an argument is wrong. It is raised before
  any call to iconik, so nothing was made. `.input` names the argument, for
  example `files[1].path`.
* `WorkflowError`: iconik refused a step, or did not answer. The workflow
  stopped there. `.result` holds every ID made before the failure, and those
  objects are still in iconik unless you asked for `clean_up_on_failure`.
  For a read, `.result` holds what was read before the failure.

What `create_asset` and `purge_asset` do not do:

* It never checks whether something already exists. Calling `create_asset`
  twice makes two assets, even with the same `external_id` and paths, and
  the same file listed twice makes two file sets and two file records.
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
    "Result",
    "ReadResult",
    "FindResult",
    "WorkflowError",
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

#: workflow name -> the names of its steps, in the order they are defined
STEPS = {
    "create-asset": [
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
                     the asset may exist in iconik without its ID being known
    format_id        the ORIGINAL format. None when no files were given
    version_id       the asset version the files belong to. None when no files
                     were given (the asset has a version; it is not read)
    file_set_ids     one file set ID per file, in the order of `files`
    file_ids         one file record ID per file, in the order of `files`
    warnings         things that did not fail the call but that you should
                     know: metadata fields that were not saved, a failed clean up
    steps_completed  names of the steps that succeeded, in the order they ran,
                     clean up steps included. The two file steps repeat once
                     per file. A failed step is never listed

    `purge_asset` only fills `asset_id` and `steps_completed`.
    """

    asset_id: str | None = None
    format_id: str | None = None
    version_id: str | None = None
    file_set_ids: list = field(default_factory=list)
    file_ids: list = field(default_factory=list)
    warnings: list = field(default_factory=list)
    steps_completed: list = field(default_factory=list)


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


class WorkflowError(Exception):
    """A step failed and the workflow stopped there.

    step        name of the failed step, for example "create-the-file-record"
    status      the HTTP status iconik answered, also when the answer was not
                JSON (a 502 page). None when no answer arrived at all (network
                error, timeout); `__cause__` is then the httpx error
    detail      the answer's body: decoded JSON, or its text when it is not
                JSON, or None when it is empty. With no answer, the error text
    file_index  position in `files` (from 0) of the file being made when a
                file step failed, otherwise None. `file_path` is its path
    result      the partial `Result`: every ID made before the failure. For
                `read_asset` and `find_asset`, the partial `ReadResult` or
                `FindResult`: what was read before the failure
    cleaned_up  True when the half-made asset was deleted and purged

    `str(error)` says all of that in one line.
    """

    def __init__(self, step, status, detail, result):
        super().__init__(step, status, detail, result)
        self.step = step
        self.status = status
        self.detail = detail
        self.result = result
        self.file_index = None
        self.file_path = None
        self.cleaned_up = False

    def __str__(self):
        text = self.step
        if self.file_index is not None:
            text += f' for files[{self.file_index}] "{self.file_path}"'
        text += " failed with " + (
            "no answer from iconik" if self.status is None else f"status {self.status}"
        )
        if self.detail is not None:
            detail = self.detail if isinstance(self.detail, str) else json.dumps(self.detail)
            # an error page can be many kilobytes; `.detail` keeps all of it
            text += ": " + (detail if len(detail) <= 500 else detail[:500] + "...")
        if not isinstance(self.result, Result):  # a read made nothing to report on
            return text
        asset = self.result.asset_id
        # only purge_asset reports these
        if self.step in STEPS["purge-asset"]:
            return f"{text}; asset {asset} was not purged"
        if not asset:
            # no answer, or a 2xx answer with no id: iconik may have made it
            if self.status is None or 200 <= self.status < 300:
                return f"{text}; the asset may exist in iconik, but its ID is not known"
            return f"{text}; no asset was made"
        if self.cleaned_up:
            return f"{text}; asset {asset} was deleted and purged"
        failed = [w for w in self.result.warnings if w.startswith("clean up failed")]
        return f"{text}; asset {asset} was left in place" + (f" ({failed[0]})" if failed else "")


def _refuse(where, problem):
    raise InputError(where, f"{where} {problem}")


def _string(where, value):
    if value is None:
        _refuse(where, "is required")
    if not isinstance(value, str):
        _refuse(where, "must be a string")


def _uuid(where, value):
    """`value` in lower case, which is how every ID is sent to iconik."""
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
    cut = path.rfind("/") if "/" in path else path.rfind("\\")
    return path[: max(cut, 0)], path[cut + 1 :]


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


def _checked_files(files):
    """`files` as a list of (storage_id, path, directory, name, size, status)."""
    if files is None:
        return []
    if not isinstance(files, (list, tuple)):
        _refuse("files", "must be a list")
    out = []
    for index, file in enumerate(files):
        at = f"files[{index}]"
        if not isinstance(file, dict):
            _refuse(at, "must be an object")
        _known(f"{at}.", file, ("storage_id", "path", "size", "status"))
        storage_id = _uuid(f"{at}.storage_id", file.get("storage_id"))
        path = file.get("path")
        directory, name = _checked_path(f"{at}.path", path)
        size = file.get("size")
        size = 0 if size is None else size
        if isinstance(size, bool) or not isinstance(size, int):
            _refuse(f"{at}.size", "must be an integer")
        if size < 0:
            _refuse(f"{at}.size", "must not be negative")
        # the largest whole number JSON keeps exact in every language (2^53 - 1)
        if size > _MAX_SIZE:
            _refuse(f"{at}.size", f"must not be more than {_MAX_SIZE}")
        status = file.get("status")
        status = "CLOSED" if status is None or status == "" else status
        if not isinstance(status, str) or status not in _FILE_STATUSES:
            _refuse(f"{at}.status", f"must be one of {', '.join(_FILE_STATUSES)}")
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
        raise WorkflowError(step, status, problem, result)
    if not isinstance(detail, dict):
        detail = {}
    # a number or an object is not an ID any later step could use
    if step in _MAKES_AN_ID and not (isinstance(detail.get("id"), str) and detail["id"]):
        raise WorkflowError(step, status, "the answer has no id", result)
    result.steps_completed.append(step)
    return detail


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
        made = _call(
            result,
            CREATE_THE_FORMAT,
            ik.post_asset_formats,
            result.asset_id,
            body=_Body({"name": "ORIGINAL", "status": "ACTIVE"}),
        )
        result.format_id = made["id"]
        # some domains answer without a version_id; the format id stands in
        result.version_id = made.get("version_id") or made["id"]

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
        except WorkflowError as error:
            # with 25 files, the step name alone does not say which one failed
            error.file_index, error.file_path = index, path
            raise

    # last, after every file: the order the contract fixes for all four libraries
    if values:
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
        result.warnings += [
            f'metadata field "{name}" is not in view {view_id} and was not saved'
            for name in values
            if name not in kept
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
            time.sleep(_CONFIRM_WAIT)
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
    backslash. The directory is sent exactly as given: no slash conversion, no
    case change, nothing collapsed.

    The steps, in order: create-the-asset, create-the-format (when there are
    files), create-the-file-set and create-the-file-record for each file in
    turn, write-the-metadata last.

    Returns a `Result`. A metadata field that the view does not have is not
    saved by iconik and does not fail the call: each one gets a line in
    `Result.warnings`.

    Raises `InputError` before any call when an argument is wrong: nothing was
    made. Raises `WorkflowError` at the first step that fails. Everything made
    so far is then left in iconik and listed in the error's `.result`, unless
    `clean_up_on_failure` is true: then the asset is deleted and purged and the
    error's `.cleaned_up` is True. When the clean up cannot first remove the
    file records with the media kept, it stops there: the asset is left in
    place, `.cleaned_up` is False and a warning says where it stopped. A
    `collection_id` that does not exist fails
    the first step, so nothing is made. A `view_id` that does not exist fails
    the last step, after the asset and its files exist. When create-the-asset
    gets no answer at all, the asset may exist in iconik without its ID being
    known: `.result.asset_id` is then None and nothing can be cleaned up.

    Not done: no bytes are uploaded, and nothing is checked for already
    existing. Calling this twice makes two assets.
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
    try:
        _create(ik, result, title, external_id, collection_id, files, view_id, values)
    except WorkflowError as error:
        if clean_up_on_failure and result.asset_id:
            try:
                _purge(ik, result.asset_id, result, _call_in_clean_up)
                error.cleaned_up = True
            except WorkflowError as cleanup:
                # the caller needs the original failure; this one is a footnote
                result.warnings.append(
                    f"clean up failed at {cleanup.step} with "
                    + (
                        "no answer from iconik"
                        if cleanup.status is None
                        else f"status {cleanup.status}"
                    )
                )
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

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
    workflows.purge_asset(ik, made.asset_id)

`create_asset` makes an asset with its format, file sets, file records and
metadata. `purge_asset` removes an asset and everything that belongs to it.
Both take the friendly client, `pythonik.friendly.Iconik`, and return a
`Result`.

Two things can go wrong, and they are different errors:

* `InputError` (a `ValueError`): an argument is wrong. It is raised before
  any call to iconik, so nothing was made. `.input` names the argument, for
  example `files[1].path`.
* `WorkflowError`: iconik refused a step, or did not answer. The workflow
  stopped there. `.result` holds every ID made before the failure, and those
  objects are still in iconik unless you asked for `clean_up_on_failure`.

What version 1 does not do:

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

import json
import math
import re
from dataclasses import dataclass, field

import httpx

from .friendly import Iconik

__all__ = ["create_asset", "purge_asset", "Result", "WorkflowError", "InputError", "STEPS"]

# Step names, exactly as the contract spells them. They are what
# `Result.steps_completed` and `WorkflowError.step` report.
CREATE_THE_ASSET = "create-the-asset"
CREATE_THE_FORMAT = "create-the-format"
CREATE_THE_FILE_SET = "create-the-file-set"
CREATE_THE_FILE_RECORD = "create-the-file-record"
WRITE_THE_METADATA = "write-the-metadata"
DELETE_THE_ASSET = "delete-the-asset"
PURGE_THE_ASSET = "purge-the-asset"

#: workflow name -> the names of its steps, in the order they are defined
STEPS = {
    "create-asset": [
        CREATE_THE_ASSET,
        CREATE_THE_FORMAT,
        CREATE_THE_FILE_SET,
        CREATE_THE_FILE_RECORD,
        WRITE_THE_METADATA,
        DELETE_THE_ASSET,
        PURGE_THE_ASSET,
    ],
    "purge-asset": [DELETE_THE_ASSET, PURGE_THE_ASSET],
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
# httpx errors that are not a RequestError (StreamError is not an HTTPError)
_HTTPX_ERRORS = (httpx.HTTPError, httpx.StreamError, httpx.InvalidURL)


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
    result      the partial `Result`: every ID made before the failure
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
        asset = self.result.asset_id
        if self.step in (DELETE_THE_ASSET, PURGE_THE_ASSET):  # only purge_asset reports these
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
        _string(f"{at}.path", path)
        # catches "media\tapes" typed where "media\\tapes" was meant
        if any(ord(c) < 0x20 or ord(c) == 0x7F for c in path):
            _refuse(f"{at}.path", "contains a control character")
        directory, name = _split(path)
        # iconik answers an empty file name with a 500, after the asset and
        # format exist
        if not name.strip(_BLANK):
            _refuse(f"{at}.path", f'"{path}" has no file name')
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


def _call(result, step, method, *args, **kwargs):
    """Run one step's iconik call; return its JSON object answer or raise."""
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
    try:
        detail = json.loads(content) if content else None
    except ValueError:
        detail = content.decode("utf-8", "replace")
    if not 200 <= status < 300:
        raise WorkflowError(step, status, detail, result)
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


def _purge(ik, asset_id, result, _call=_call):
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
                   True: when a step fails, delete and purge the half-made
                   asset before raising. Default False: leave it in place.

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
    error's `.cleaned_up` is True. A `collection_id` that does not exist fails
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


def purge_asset(ik, asset_id):
    """Remove an asset and everything that belongs to it.

    Deleting alone only marks the asset DELETED and leaves its formats, file
    sets and file records active. This deletes the asset and then purges it.
    iconik removes the parts over a few seconds, so they disappear shortly
    after this returns.

    An asset that is already deleted is still purged: iconik
    answers 400 to the delete, and the purge goes ahead. `steps_completed` is
    then just ["purge-the-asset"]. An asset that does not exist, or was
    already purged, raises `WorkflowError` at "delete-the-asset" with status
    404.

    Returns a `Result` with `asset_id` and `steps_completed`. Raises
    `InputError` when `asset_id` is not a UUID string, before any call.
    """
    _friendly(ik)
    asset_id = _uuid("asset_id", asset_id)
    result = Result(asset_id=asset_id)
    _purge(ik, asset_id, result)
    return result

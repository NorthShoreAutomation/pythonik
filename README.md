# pythonik

A complete, generated Python SDK for the [iconik](https://app.iconik.io) media management API.

- **15 services**, one subpackage each: `pythonik.acls`, `pythonik.assets`, `pythonik.auth`, `pythonik.automations`, `pythonik.files`, `pythonik.jobs`, `pythonik.metadata`, `pythonik.ml`, `pythonik.notifications`, `pythonik.search`, `pythonik.settings`, `pythonik.stats`, `pythonik.transcode`, `pythonik.users`, `pythonik.usersnotifications`
- **Every operation in every service** — generated from iconik's published OpenAPI specs with [openapi-python-client](https://github.com/openapi-generators/openapi-python-client). Fully typed (attrs models, `py.typed`), sync and async for every endpoint (httpx).
- **2.0 is a rewrite with a 1.x compatibility layer**: 1.x was hand-written and covered a subset of the API; 2.0 is generated and covers the complete API surface (1062 endpoints). The full 1.x interface (`pythonik.client.PythonikClient`, `pythonik.specs.*`, `pythonik.models.*`) still ships and works unchanged — see [COMPAT.md](COMPAT.md) for the short list of deviations.

## Install

```sh
pip install nsa-pythonik
```

The package is published as `nsa-pythonik`. The name you import is still `pythonik`.

Requires Python >= 3.10.

## Usage

Set your `App-ID` / `Auth-Token` credentials **once, on the client**; every call through that client is authenticated. Each service has its own base URL, `https://app.iconik.io/API/<service>`:

```python
import os

from pythonik.assets import Client
from pythonik.assets.api.assets import get_assets_by_asset_id

client = Client(
    base_url="https://app.iconik.io/API/assets",
    headers={
        "App-ID": os.environ["ICONIK_APP_ID"],
        "Auth-Token": os.environ["ICONIK_AUTH_TOKEN"],
    },
)

asset = get_assets_by_asset_id.sync(asset_id="some-asset-uuid", client=client)
print(asset)
```

Every endpoint module offers `sync`, `sync_detailed`, `asyncio`, and `asyncio_detailed`. The `*_detailed` variants return a `Response` with status code, headers, and the parsed body.

API function paths mirror the REST API: `GET /v1/assets/{asset_id}/versions/` on the assets service is `pythonik.assets.api.assets.get_assets_by_asset_id_versions`. If you know the endpoint, you know the function.

All subpackages share one client implementation (`pythonik._base`) — a `Client` built for one service works for another by swapping `base_url`, and cross-service `isinstance` checks on errors/types behave as expected.

## Friendly client

`pythonik.friendly.Iconik` gives every operation a human name — the same 1071 names the iconik CLI uses — with one client for all 15 services:

```python
from pythonik.friendly import Iconik

ik = Iconik(app_id, auth_token)
ik.put_asset_metadata(asset_id, view_id, body=values)   # PUT /v1/assets/{id}/views/{view_id}/
files = ik.get_asset_files(asset_id).parsed
```

Path parameters are positional, `body` and any query/header parameters are keyword-only, and every method returns the generated `Response` (`.status_code`, `.parsed`). Endpoint modules are imported on first call, so importing `Iconik` stays fast.

Requests time out after 60s by default; override with `Iconik(app_id, auth_token, timeout=httpx.Timeout(300.0))` (or `timeout=None` to wait forever). Self-hosted iconik? Pass `base_url`:

```python
ik = Iconik(app_id, auth_token, base_url="https://iconik.example.com/API")
```

The 30 operations iconik's specs mark unauthenticated — the login and SAML flows — send **no** auth headers, matching the spec; the one operation that declares only `App-ID` sends only that. `close()` (or using `Iconik` as a context manager) closes every client it built; calling a method afterwards raises `RuntimeError`.

One known gap: `post_auth_saml_idp` is unusable. Its spec declares two request content types (JSON and XML) and the generator collapses them into a union that can't be satisfied — it needs a spec fix, not an SDK workaround.

## Workflows

A workflow does one real task that takes several iconik calls. There are four: `create_asset` and `purge_asset`, which change things, and `read_asset` and `find_asset`, which only read. All take the friendly client.

```python
from pythonik import workflows
from pythonik.friendly import Iconik

ik = Iconik(app_id, auth_token)

made = workflows.create_asset(
    ik,
    title="Interview",
    collection_id=collection_id,
    files=[{"storage_id": storage_id, "path": "media/2026/interview.mov", "size": 1048576}],
    metadata={"view_id": view_id, "values": {"Reporter": "Ada", "Keywords": ["news", "sport"]}},
)
print(made.asset_id, made.format_id, made.file_ids, made.warnings)

whole = workflows.read_asset(ik, made.asset_id)
print(whole.asset["title"], [f["name"] for f in whole.formats], whole.metadata)

found = workflows.find_asset(ik, storage_id=storage_id, path="media/2026/interview.mov")
print([match["asset_id"] for match in found.matches])

workflows.purge_asset(ik, made.asset_id)
```

The first argument must be a `pythonik.friendly.Iconik`. The 1.x `PythonikClient` is refused with a `TypeError`.

### What `create_asset` and `purge_asset` do not do

- It never checks whether something already exists. Calling `create_asset` twice makes two assets, even with the same `external_id` and the same paths. The same file listed twice makes two file sets and two file records.
- It uploads no bytes. It only records where the files are, so they must already be on the storage, or arrive later (status `AWAITED`).
- It never resends a request. A step that got no answer is not tried again, because iconik may already have made the object.
- When `create-the-asset` gets no answer at all, the asset may still exist in iconik without its ID being known. `error.result.asset_id` is then `None` and nothing can be cleaned up.
- The UUID version is not checked, so a well-shaped but invalid ID passes the local check and iconik refuses it.
- Whitespace means only space, tab, line feed and carriage return, so a title made only of other Unicode spaces is accepted.
- A purge repeated within a few seconds of the first can fail at `purge-the-asset` with 404 while iconik is still removing the parts.
- When a step fails, what was made so far stays in iconik, unless you pass `clean_up_on_failure=True`.

### `create_asset(ik, *, title, external_id=None, collection_id=None, files=None, metadata=None, clean_up_on_failure=False)`

It creates the asset, then its ORIGINAL format and one file set and one file record per file, then writes the metadata, in that order. Everything after `ik` must be passed by keyword. Only `title` is required. For every other argument, `None` is the same as leaving it out.

| Argument | Meaning |
|---|---|
| `title` | The asset's title. A string that is not empty. Sent exactly as given. |
| `external_id` | An ID from another system, stored on the asset. `""` is the same as leaving it out. |
| `collection_id` | Put the asset in this collection. `""` is the same as leaving it out. |
| `files` | A list of dicts, one per file. No files, or an empty list: no format is made. |
| `metadata` | A dict with `view_id` and `values`. |
| `clean_up_on_failure` | `True`: when a step fails, remove the half-made asset before raising, the way `purge_asset` does by default, so no media is deleted. Default `False`. |

Every ID (`collection_id`, `storage_id`, `view_id`, `asset_id`) is a string shaped like a UUID: 8-4-4-4-12 hex digits. IDs are sent to iconik in lower case, whatever case you used.

Each file is a dict with these keys:

| Key | Meaning |
|---|---|
| `storage_id` | Required. The storage the file is on. |
| `path` | Required. Where the file is on that storage: directory plus file name. See below. |
| `size` | Size in bytes: an `int` from `0` to `9007199254740991`. Default `0`. A float, a bool or a string is refused. |
| `status` | The file record's status. Default `"CLOSED"` (the file is complete on the storage). Use `"AWAITED"` for a file that will arrive later. The full list: `OPEN`, `GROWING`, `AWAITED`, `CLOSED`, `FAILED`, `ARCHIVED`, `MISSING`, `REDISCOVERED`, `DELETED`, in exact upper case. |

**Paths.** The path is split into a directory and a file name. Leading `/` and `\` are dropped, so you do not need a leading slash. If the path has a `/`, it is cut at the last `/`. A path with no `/` at all is cut at the last `\`, which is what a Windows storage needs. With neither, the file is at the storage root. The directory is sent exactly as given: no slash conversion, no case change, `//` and `..` are not collapsed.

| `path` | Directory | File name |
|---|---|---|
| `"media/2026/a.mov"` | `media/2026` | `a.mov` |
| `"/media/2026/a.mov"` | `media/2026` | `a.mov` |
| `"a.mov"` | the storage root | `a.mov` |
| `r"D:\Media\Raw\a.mov"` | `D:\Media\Raw` | `a.mov` |
| `r"media/take\1.mov"` | `media` | `take\1.mov` |

Write Windows paths as raw strings (`r"..."`) or double the backslashes. In a normal string `"media\tapes"` holds a tab character, and a path with a control character is refused. A path with no file name, such as `"dir/"`, is refused too.

**Metadata.** `metadata` is `{"view_id": ..., "values": {...}}`. `values` maps a field name to one value or to a list of values. A value is a `str`, an `int`, a `float` or a `bool`. `None`, a dict, or a list holding one of those is refused. Field names are case-sensitive. If `values` is missing or empty, nothing is written. A field that the view does not have is not saved by iconik and does not fail the call: each one gets a line in `made.warnings`, such as `metadata field "Camera" is not in view <view_id> and was not saved`.

**The result.** `create_asset` returns a `workflows.Result`:

| Field | Meaning |
|---|---|
| `asset_id` | The new asset. `None` only inside an error at `create-the-asset`. |
| `format_id` | The ORIGINAL format. `None` when no files were given. |
| `version_id` | The asset version the files belong to. `None` when no files were given. The asset does have a version; the workflow does not read it. |
| `file_set_ids` | One file set ID per file, in the order of `files`. |
| `file_ids` | One file record ID per file, in the order of `files`. |
| `warnings` | Things that did not fail the call but that you should know: metadata fields that were not saved (sorted by name), and a clean up that failed. |
| `steps_completed` | The names of the steps that succeeded, in the order they ran: `create-the-asset`, `create-the-format`, then `create-the-file-set` and `create-the-file-record` once per file, then `write-the-metadata`. Clean up steps (`remove-the-file-sets`, `confirm-the-file-sets-are-gone` once per call, `delete-the-asset`, `purge-the-asset`) are listed too when they ran and succeeded. A failed step is never listed. |

### `purge_asset(ik, asset_id, *, delete_source=False)`

It removes an asset and its records from iconik and **keeps its media on storage**.

Why it is more than a delete and a purge: iconik's purge deletes the real media of every file record the asset has, within about 30 seconds. That includes media a file record was only registered against (tested live 2026-12-09). So the workflow takes four steps:

1. `remove-the-file-sets`: remove the asset's file sets and file records with the bytes kept.
2. `confirm-the-file-sets-are-gone`: ask iconik until it lists no file set and no file. It asks at most 30 times, 2 seconds apart, so for about one minute.
3. `delete-the-asset`.
4. `purge-the-asset`. iconik removes the asset's parts over the few seconds after this.

If step 1 or 2 fails, the asset is neither deleted nor purged, so the media is not at risk. File records that are still listed after the last time raise `WorkflowError` at `confirm-the-file-sets-are-gone` with the detail `the file records are still listed, so the asset was not purged and its media is untouched`. The media is then untouched, but the file records were already removed for good, so the asset stays in iconik with no file records. Calling `purge_asset` again finishes the purge.

Known limits: a file record added to the asset between the last empty listing and the purge (for example by a storage scan) would have its media deleted. Whether iconik's file listing covers older versions of the asset was not verified.

**WARNING: `delete_source=True` deletes the media.** Steps 1 and 2 are skipped, and iconik's purge deletes the real media of every file record the asset has from storage.

It returns a `Result` with only `asset_id` and `steps_completed` filled. `delete_source` is keyword-only, and anything but a bool is refused with `delete_source must be a boolean`.

- An asset that is already deleted is still purged. iconik refuses the second delete with a 400, and the workflow carries on to the purge. `delete-the-asset` is then not in `steps_completed`.
- With `delete_source=True`, an asset that does not exist, or was already purged, raises `WorkflowError` at `delete-the-asset` with status 404. Tested live 2026-12-09: for an asset that has no file sets, for one that is already deleted and for one that does not exist, `remove-the-file-sets` answers 2xx and iconik lists no file set and no file. So an asset with no file sets is purged like any other, a purge that was interrupted is finished by running it again, and an asset that does not exist raises `WorkflowError` at `delete-the-asset` with status 404 by default too, with steps 1 and 2 in `steps_completed`.

### `read_asset(ik, asset_id, *, metadata_view_id=None, include=(), page_size=100)`

It reads everything `create_asset` makes, in one call: the asset, its formats, file sets and files, the storages they are on, and its metadata. It only reads, so it changes nothing in iconik.

```python
whole = workflows.read_asset(ik, asset_id, include=["proxies", "keyframes"])

print(whole.asset["title"], whole.asset["status"], whole.collection_ids)
for format in whole.formats:
    for file_set in format["file_sets"]:
        storage = whole.storages.get(file_set["storage_id"])  # None when the storage is gone
        for file in file_set["files"]:
            print(format["name"], storage and storage["name"], file["directory_path"], file["name"], file["status"])
for name, field in whole.metadata.items():
    print(name, [v["value"] for v in field["values"]])
print(whole.warnings)
```

| Argument | Meaning |
|---|---|
| `asset_id` | The asset to read. |
| `metadata_view_id` | Read the metadata through this view. Left out: every value stored on the asset. See below. |
| `include` | A list of extras to read as well: `"proxies"`, `"keyframes"`. Each at most once. |
| `page_size` | How many objects to ask iconik for at a time: 1 to 100, default 100, which is the most iconik gives. It never changes what comes back, only how many calls it takes. |

It returns a `workflows.ReadResult`. Every object in it is the dict iconik answered: every field iconik sent, also ones the generated models do not know, with nothing renamed or dropped. Every list is in the order iconik answered, with nothing removed.

| Field | Meaning |
|---|---|
| `asset` | The asset. |
| `collection_ids` | The IDs of the collections the asset is in: the asset's `in_collections` list as iconik answered it. |
| `formats` | The formats, in the order iconik answered. Each has a `file_sets` list added, and each file set a `files` list. IDs are matched exactly, letter case included. |
| `unattached_file_sets`, `unattached_files` | A file set whose format, or a file whose file set, was not among what iconik listed. Normally empty. Each entry also gets a line in `warnings`, so nothing is dropped silently. |
| `storages` | A dict of storage ID to storage, for every storage a file set or a file is on. Each storage is read once. The keys are the IDs as iconik gave them. |
| `metadata` | A dict of field name to what iconik stores for it. `{}` when the asset has no metadata. |
| `proxies`, `keyframes` | Lists when asked for with `include`, otherwise `None`. Their objects carry signed download URLs that work for a limited time: treat them as sensitive and do not log them. |
| `warnings` | Things that did not fail the call but that you should know. |
| `steps_completed` | One entry per call that succeeded: the name of its step, in the order the calls were made. A storage or metadata read that was answered 404 is not listed. |

**Metadata.** The two ways of reading give different shapes, and each keeps iconik's own:

- Without `metadata_view_id`: every field that has a value on the asset, whatever view wrote it, system fields included. Each is `{"name": ..., "type": ..., "values": [{"value": ...}]}`.
- With `metadata_view_id`: the fields of that view, also the ones with no value. Each is `{"date_created": ..., "field_values": [{"value": ...}]}`.

**What is not a failure.**

- A deleted asset is returned like any other, with `whole.asset["status"] == "DELETED"`. Its parts are still there until it is purged.
- An asset with no metadata gives `metadata == {}`. With `metadata_view_id`, iconik answers 404 both for "no metadata" and for "no such view", so you get `{}` and the warning `metadata view <id> answered 404: the asset has no metadata, or the view does not exist`.
- A storage that no longer exists is left out of `storages` and gets the warning `storage <id> does not exist`. Only a 404 is let through: any other answer from a storage, a 403 included, raises.

**What it does not do.**

- It reads the asset's current version only. iconik does not list the formats, file sets and files of older versions.
- It does not read the storages of proxies and keyframes.
- It never resends a request.

An asset that does not exist raises `WorkflowError` at `read-the-asset` with status 404. Any other step that iconik refuses raises too, and `error.result` is a `ReadResult` holding what was read before it. The list the failed step was reading is not in it, even if some of its pages were read, and an empty `file_sets` or `files` list in it may only mean the step that fills it did not run.

**How lists are read.** Each list (formats, file sets, files, proxies, keyframes) is asked for `page_size` objects at a time, and is read until iconik answers a page with no objects. A page that comes back short is not taken as the end, because iconik cuts pages to its own limit without saying so. So every list costs one call more than it has pages: an asset with a few formats, file sets and files takes two calls for each of those lists.

### `find_asset(ik, *, storage_id, path, page_size=100)`

It answers "does this file already have an asset": it finds the file records at one path on a storage. Make this check before `create_asset`, which never looks.

```python
found = workflows.find_asset(ik, storage_id=storage_id, path="media/2026/interview.mov")
if found.matches:
    print("already there:", [match["asset_id"] for match in found.matches])
else:
    workflows.create_asset(ik, title="Interview", files=[{"storage_id": storage_id, "path": "media/2026/interview.mov"}])
```

The `path` is split into a directory and a file name exactly as `create_asset` splits a file's path, and the same paths are refused. It returns a `workflows.FindResult` with `matches` and `steps_completed`. `matches` is a list with one dict per file record found, holding five fields picked from it: `asset_id`, `file_id`, `file_set_id`, `format_id` and `status` (the file record's status). Each is a `str` that is not empty, or `None` when the record has no such value. No file record at the path is not an error: `matches` is then empty.

- **The match is exact.** A different letter case finds nothing. `"media/a.mov"` does not find a record stored as `media\a.mov`. Write the path the way that storage stores it. A `*` or `?` in the file name stands for itself, never for a wildcard. Names must also be in the same Unicode form: a decomposed accent does not match a composed one.
- **A new file record may not be found yet.** A record made a moment ago can take a second or so to show up. The record of a purged asset can still be found for up to a few minutes after the purge.
- **Deleted things are returned.** A file record with status `"DELETED"` is a match. So is the file record of a deleted asset, until the asset is purged, and its `status` does not say that the asset is deleted. Call `read_asset` on the match to see the asset's status.
- **A path registered twice gives two matches**, in the order iconik gives them.
- A storage that does not exist raises `WorkflowError` with status 404.

### When an argument is wrong: `InputError`

Arguments are checked before any call to iconik. A wrong one raises `workflows.InputError`, a `ValueError`. Nothing was made, so there is nothing to clean up.

```python
try:
    workflows.create_asset(ik, title="Interview", files=[{"storage_id": storage_id, "path": "dir/"}])
except workflows.InputError as error:
    print(error.input)  # files[0].path
    print(error)        # files[0].path "dir/" has no file name
```

`error.input` names the argument the way you wrote it (`title`, `files[1].path`, `metadata.values.Reporter`, `include[0]`). Only the first problem found is reported. An argument name that does not exist is a `TypeError`, as for any Python function.

### When a step fails: `WorkflowError`

A workflow stops at the first step that iconik does not answer with a 2xx status, or does not answer at all, and raises `workflows.WorkflowError`:

| Attribute | Meaning |
|---|---|
| `step` | The step that failed, for example `"create-the-file-record"`. |
| `status` | The HTTP status iconik answered, also when the answer was not JSON, such as a 502 page. `None` when no answer arrived at all (network error, timeout); `error.__cause__` is then the `httpx` error. |
| `detail` | The answer's body: decoded JSON, or the text when it is not JSON, or `None` when it is empty. With no answer, the error text. When a create step is answered 2xx without an `id` that is a non-empty string, it is `the answer has no id`. A read that is answered 2xx with something it cannot use gets a text that starts with `the answer`, such as `the answer has no list of objects`. |
| `file_index` | The position in `files`, from 0, of the file being made when a file step failed. Otherwise `None`. `file_path` is that file's path. |
| `result` | A `Result` with every ID made before the failure. For `read_asset`, a `ReadResult` with what was read before the failure. For `find_asset`, a `FindResult` whose `matches` is always empty, also when earlier pages were read. |
| `cleaned_up` | `True` when the half-made asset was deleted and purged. `False` when the clean up stopped, also when it stopped before the delete and left the asset in place. |

`str(error)` says all of it in one line, so logging the message is enough:

```
create-the-file-set for files[1] "media/b.mov" failed with status 400: {"errors": ["..."]}; asset 6f1c... was left in place
```

Without `clean_up_on_failure=True`, clean up by hand, or keep the asset and fix it:

```python
try:
    made = workflows.create_asset(ik, title="Interview", files=files)
except workflows.WorkflowError as error:
    if error.status is None or error.status >= 500:
        print("iconik did not answer or is having trouble, try again later:", error)
    if error.result.asset_id:  # None when create-the-asset failed or got no answer
        workflows.purge_asset(ik, error.result.asset_id)
    raise
```

With `clean_up_on_failure=True` the workflow does that purge itself and sets `error.cleaned_up`. The clean up always keeps the media: it takes the same four steps as `purge_asset` without `delete_source`. If the clean up fails too, the error raised is still the original one, `error.cleaned_up` is `False`, and `error.result.warnings` holds a line such as `clean up failed at purge-the-asset with status 500`. When it fails at `remove-the-file-sets` or `confirm-the-file-sets-are-gone`, the asset is left in place, neither deleted nor purged.

Which step fails for a wrong ID: a `collection_id` that does not exist fails `create-the-asset`, the first step, so nothing is made. A `view_id` that does not exist fails `write-the-metadata`, the last step, after the asset and its files exist.

Both error types can be pickled.

## Upgrading from 1.x

Nothing to change: 2.0 vendors the 1.x implementation, so existing code keeps working —

```python
from pythonik.client import PythonikClient

client = PythonikClient(app_id=app_id, auth_token=auth_token, timeout=10)
asset = client.assets().get(asset_id)   # pythonik.models.base.Response(.response, .data)
```

The 1.x test suite runs against this package on every regeneration. The compat layer is frozen at the 1.x surface (~100 methods across 6 spec classes); use the generated subpackages for everything 1.x didn't cover. Deviations from 1.x (debug prints removed, loguru dropped): [COMPAT.md](COMPAT.md).

## How it's built

**This package is generated — don't edit it by hand.** It is emitted by [NorthShoreAutomation/iconik-sdk-generator](https://github.com/NorthShoreAutomation/iconik-sdk-generator), which fetches iconik's live OpenAPI specs, applies lossless overlay fixes (deterministic operationIds, client-level auth via injected security schemes, enum/oneOf/content-type repairs — all bigint-safe), runs openapi-python-client per service, and merges the 15 clients into this one package. The full pipeline and the iconik spec quirks knowledge base live in that repo.

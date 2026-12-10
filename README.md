# pythonik

A complete, generated Python SDK for the [iconik](https://app.iconik.io) media management API.

- **15 services**, one subpackage each: `pythonik.acls`, `pythonik.assets`, `pythonik.auth`, `pythonik.automations`, `pythonik.files`, `pythonik.jobs`, `pythonik.metadata`, `pythonik.ml`, `pythonik.notifications`, `pythonik.search`, `pythonik.settings`, `pythonik.stats`, `pythonik.transcode`, `pythonik.users`, `pythonik.usersnotifications`
- **Every operation in every service** — generated from iconik's published OpenAPI specs with [openapi-python-client](https://github.com/openapi-generators/openapi-python-client). Fully typed (attrs models, `py.typed`), sync and async for every endpoint (httpx).
- **2.0 is a rewrite with a 1.x compatibility layer**: 1.x was hand-written and covered a subset of the API; 2.0 is generated and covers the complete API surface (1109 endpoints). The full 1.x interface (`pythonik.client.PythonikClient`, `pythonik.specs.*`, `pythonik.models.*`) still ships and works unchanged — see [COMPAT.md](COMPAT.md) for the short list of deviations.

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

`pythonik.friendly.Iconik` gives every operation a human name — the same 1118 names the iconik CLI uses — with one client for all 15 services:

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

A workflow does one real task that takes several iconik calls. There are six: `create_asset`, `update_asset`, `publish_asset` and `purge_asset`, which change things, and `read_asset` and `find_asset`, which only read. All take the friendly client.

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

workflows.update_asset(ik, made.asset_id, title="Interview, final cut", collections={"add": [other_collection_id]})

workflows.purge_asset(ik, made.asset_id)
```

The first argument must be a `pythonik.friendly.Iconik`. The 1.x `PythonikClient` is refused with a `TypeError`.

### What `create_asset` and `purge_asset` do not do

- It never checks whether the asset or a file already exists. Calling `create_asset` twice makes two assets, even with the same `external_id` and the same paths. The same file listed twice makes two file sets and two file records.
- What it does read first is what you named by ID: the metadata view (when `metadata` has values), the collection, and each storage the files name, once. One that does not exist fails its check (`check-the-view-exists`, `check-the-collection-exists`, `check-the-storage-exists`) with status 404 before anything is made, and `error.safe_to_run_again` is `True`. For a storage, `error.file_index` is the first file that names it. Tested 2026-12-10 in the NSA DEMO domain: each of the three reads answers 200 for an ID that exists and 404 for a well-formed one that does not.
- Those checks cost one read call each, and you need permission to read views, collections and storages: without it the check is answered 403 and nothing is made.
- A check only looks at the status of the answer. A collection whose status is `DELETED`, a storage that is not active, and a view that lacks the fields you give all pass.
- It uploads no bytes. It only records where the files are, so they must already be on the storage, or arrive later (status `AWAITED`).
- It never resends a request. A step that got no answer is not tried again, because iconik may already have made the object.
- When a create step gets no answer at all (`error.kind` is `"no-answer"`), what it was making may still exist in iconik without its ID being known: the asset, the format, a file set or a file record. It is then not in `error.result`. After `create-the-asset`, `error.result.asset_id` is `None` and nothing can be cleaned up; after the other steps, purging the asset removes the lost part with it.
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

**Paths.** The path is split into a directory and a file name. Leading `/` and `\` are dropped, so you do not need a leading slash. If the path has a `/`, it is cut at the last `/`. A path with no `/` at all is cut at the last `\`, which is what a Windows storage needs. With neither, the file is at the storage root. The directory is sent as given: no slash conversion, no case change, `//` and `..` are not collapsed. Only the `/` and `\` the directory ends in are dropped, every one and of either kind (`D//two//f.mov` gives `D//two`, `D/odd\/f.mov` gives `D/odd`), because iconik drops them when it stores the directory and then does not find it with them.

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
| `metadata_not_saved` | The names of the metadata fields iconik did not save, sorted. Empty when all were saved. Each also has a line in `warnings`. |
| `steps_completed` | One name per call that succeeded, not per distinct step, in the order they ran: the checks (`check-the-view-exists`, `check-the-collection-exists`, `check-the-storage-exists` once per storage), `create-the-asset`, `create-the-format`, then `create-the-file-set` and `create-the-file-record` once per file, then `write-the-metadata`. Clean up steps (`remove-the-file-sets`, `confirm-the-file-sets-are-gone` once per call, `delete-the-asset`, `purge-the-asset`) are listed too when they ran and succeeded. A failed step is never listed. |

### `purge_asset(ik, asset_id, *, delete_source=False)`

It removes an asset and its records from iconik and **keeps its media on storage**.

Why it is more than a delete and a purge: iconik's purge deletes the real media of every file record the asset has, within about 30 seconds. That includes media a file record was only registered against (tested live 2026-12-09). So the workflow takes four steps:

1. `remove-the-file-sets`: remove the asset's file sets and file records with the bytes kept.
2. `confirm-the-file-sets-are-gone`: ask iconik until it lists no file set and no file. It asks at most 30 times, 2 seconds apart, so for about one minute.
3. `delete-the-asset`.
4. `purge-the-asset`. iconik removes the asset's parts over the few seconds after this.

If step 1 or 2 fails, the asset is neither deleted nor purged, so the media is not at risk. File records that are still listed after the last time raise `WorkflowError` at `confirm-the-file-sets-are-gone` with the kind `"file-records-still-listed"`, no status, and the detail `the file records are still listed, so the asset was not purged and its media is untouched`. The media is then untouched, but the file records were already removed for good, so the asset stays in iconik with no file records. Calling `purge_asset` again finishes the purge.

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

### `update_asset(ik, asset_id, *, title=None, external_id=None, metadata=None, collections=None, formats=None, file_sets=None, files=None, delete_source=False)`

It changes an existing asset and any of its parts. Only what you give is touched: each change is a partial PATCH holding only the fields you gave. Only `asset_id` is required, and at least one thing to change must be given. Every ID you give is sent in lower case; an ID iconik answers is used exactly as answered.

What is the same as leaving something out:

- `None`, for every argument but `asset_id`, and for every key of an entry but its `id`.
- `""` for `title` and `external_id`, and for the `name`, `base_dir`, `status` and `path` of an entry.
- `{}` for `collections`, `formats`, `file_sets` and `files`.
- `[]` for an `add`, `change` or `remove` list.
- `metadata` whose `values` is missing, `None` or `{}`: nothing is written, and it does not count as something to change.

Nothing else is. `metadata` must always have a valid `view_id`, so `metadata={}` raises `InputError` (`metadata.view_id is required`). A `size` of `0` is a value and is sent. `delete_source` must be a `bool` or `None`. A string made only of spaces is a value too: it is sent as given, except for `title`, which is refused.

```python
done = workflows.update_asset(
    ik,
    asset_id,
    title="Interview, final cut",
    metadata={"view_id": view_id, "values": {"Reporter": "Ada", "Notes": []}},  # [] clears Notes
    collections={"add": [new_collection_id], "remove": [old_collection_id]},
    formats={"change": [{"id": format_id, "name": "MASTER"}]},
    file_sets={"change": [{"id": file_set_id, "base_dir": "media/2027"}], "remove": [old_file_set_id]},
    files={
        "add": [{"storage_id": storage_id, "path": "media/2027/b-roll.mov", "size": 2048}],
        "change": [{"id": file_id, "status": "CLOSED", "path": "media/2027/interview.mov"}],
        "remove": [stale_file_id],
    },
)
print(done.file_ids, done.warnings, done.steps_completed)
```

| Argument | Meaning |
|---|---|
| `asset_id` | The asset to change. |
| `title` | A new title. Not only whitespace. `""` is the same as leaving it out. |
| `external_id` | A new ID from another system, sent as given. `""` is the same as leaving it out, so it cannot be emptied here. |
| `metadata` | `{"view_id": ..., "values": {...}}`, as `create_asset` takes it. `view_id` is required, also when there are no values. iconik merges by field: a field you give is replaced, the others keep their values. A field given as `[]` is cleared. A field the view does not have is not saved and gets a line in `warnings`. |
| `collections` | `{"add": [collection IDs], "remove": [collection IDs]}`. Adding to a collection the asset is already in is harmless. Removing from one it is not in is a warning, not a failure, and so is a collection ID that does not exist: it only gives that warning. |
| `formats` | `{"change": [{"id": format_id, "name": "..."}]}`. Only the name can be changed. Formats cannot be removed here. |
| `file_sets` | `{"change": [{"id": ..., "name": ..., "base_dir": ...}], "remove": [file set IDs]}`. A removed file set goes with its file records, and its media is kept. One that is not on the asset is a warning, not a failure. |
| `files` | `{"add": [...], "change": [...], "remove": [file record IDs]}`. See below. |
| `delete_source` | **WARNING: `delete_source=True` deletes the media** of every file set in `file_sets["remove"]`: each is deleted and then purged, and iconik deletes its media within about 10 seconds. A file set that is not on the asset is not purged. Default `False`: the media is kept. It affects nothing else. |

**`files`.**

- `add`: the dicts `create_asset` takes in `files`, checked the same way. Each gets one new file set and one new file record, made as `create_asset` makes them, under the asset's format named `ORIGINAL`. That format is looked for first (the first one named exactly `ORIGINAL` that is not deleted) and made when there is none. Nothing else is looked up: a file that is already registered is registered again.
- `change`: `{"id": file_record_id, "status": ..., "size": ..., "path": ...}`. A `path` is split as `create_asset` splits it and sent as `directory_path`, `name` and `original_name`. Only the file record changes: its file set keeps its name and `base_dir` (use `file_sets["change"]`), and no bytes are moved.
- `remove`: removes the file record only. It never deletes the media, and the file set stays, also when it is left empty. To remove a file together with its file set, use `file_sets["remove"]`. A file record that is not on the asset is a warning, not a failure.

An entry of a `change` list needs its `id` and at least one other key. An ID may be in a list once, and not in both `change` and `remove` of the same part, or in both `add` and `remove` of `collections`.

**The order is fixed**, whatever order you write the arguments in: `read-the-asset`, `check-the-view-exists`, `check-the-collection-exists` (once per collection in `collections["add"]`), `check-the-storage-exists` (once per storage the files in `files["add"]` name), `change-the-asset`, `change-the-format`, `change-the-file-set`, `change-the-file-record`, `read-the-formats` (and `create-the-format` when needed), `create-the-file-set` and `create-the-file-record` for each added file, `remove-the-file-record`, `remove-the-file-set` (each followed by `purge-the-file-set` with `delete_source=True`), `write-the-metadata`, `add-to-collection`, `remove-from-collection`. A step runs once per entry, and only when it has something to do.

**The result** is a `workflows.Result`. `asset_id` is the asset. `format_id` and `version_id` are those of the `ORIGINAL` format the added files were put under, found or made, and `None` when no files were added. `file_set_ids` and `file_ids` hold what was made for `files["add"]`, in order. `metadata_not_saved` names the metadata fields iconik did not save. `warnings` holds, in this order: `file record <id> is not on the asset, so there was nothing to remove`, `file set <id> is not on the asset, so there was nothing to remove`, metadata fields that were not saved, and `the asset is not in collection <id>, so there was nothing to remove`. `steps_completed` has one entry per call that succeeded; a removal that only gave a warning is not in it.

**When it fails.** It stops at the first step that fails and raises `WorkflowError`. **Nothing is undone**, and `cleaned_up` is always `False`: `error.result.steps_completed` lists every call that was made. `error.file_list` names the list the failed step was working through, such as `"file_sets.remove"`, and `error.file_index` the position in it.

- An asset that does not exist fails `read-the-asset` with status 404.
- A metadata view, a collection in `collections["add"]` or a storage in `files["add"]` that does not exist fails its check with status 404, right after the asset is read and before anything is changed. `error.file_list` and `error.file_index` name the entry: the position in `collections.add`, or in `files.add` the first file that names the storage (with `error.file_path`). `error.safe_to_run_again` is `True`.
- A deleted asset fails `read-the-asset` with the kind `"asset-is-deleted"`, no status, and the detail `the asset is deleted`, and nothing is changed. iconik itself would have accepted the changes, which is why the asset is read first.
- A failed update can be run again, with one caveat. Entries of `files["add"]` that already succeeded would be added a second time: take out the first `len(error.result.file_ids)` entries first. Everything else can be sent again: a removal that was already made gives a warning, and changes, metadata and collection adds are harmless to repeat. `error.safe_to_run_again` is `False` exactly when that caveat applies.
- When `error.result.file_set_ids` is longer than `file_ids`, the last file set has no file record. Running the update again makes a file set for that file again; the first one stays on the asset, empty.

**Limits of `update_asset`.** Lines marked tested were tested against a live domain on 2026-12-09; the others were not tested live.

- Only what you give is touched: a PATCH with one field leaves the others as they are (tested on the asset, a format, a file set and a file record).
- iconik silently ignores a field it does not know in a PATCH of an asset (tested). `update_asset` only sends `title` and `external_id`.
- iconik's spec marks every field of these PATCH bodies as required, though iconik accepts a partial body (tested), so the bodies are sent as raw JSON.
- A deleted asset is not changed. iconik answers 200 to a PATCH of a deleted asset (tested), so the asset is read first, which costs one GET on every update.
- The asset is checked once. One that is deleted after that read, while the update runs, is still changed.
- Nothing is undone and there is no clean up. `steps_completed` and the IDs in the partial result say what was done.
- A file record or file set to remove that is not on the asset is a warning, not a failure. iconik answers 404 both for one that is already gone and for one that belongs to another asset, and the two cannot be told apart. So a wrong ID in `files["remove"]` or `file_sets["remove"]` only gives a warning. Tested: removing the same file set, or the same file record, twice answers 204, then 404.
- An ID that belongs to another asset never changes that asset: iconik answers 404 to changing a format, file set or file record, to removing a file record or file set (with and without `delete_source`), and to the file set purge, and the other asset is untouched (tested). In a `change` list that 404 fails the step.
- With `delete_source=True`, a file set whose delete is answered 404 is not purged. When a file set's delete succeeded and its purge failed, running the update again finishes the job: iconik answers 200 to the second delete, and the purge then goes through (tested).
- A 404 from `purge-the-file-set` is a failure.
- Whether a file is already registered is not looked up before `files["add"]`: one that is, is registered again. Its storage is read first, and so is the `ORIGINAL` format: the first named exactly `ORIGINAL` whose status is not `DELETED`. Every page of formats is read, so adding files costs at least three GETs.
- The checks cost read calls: one for the view when `metadata` has values, one per collection in `collections["add"]`, one per distinct storage in `files["add"]`. You need permission to read views, collections and storages; without it the check is answered 403 and nothing is changed. Tested 2026-12-10 in the NSA DEMO domain: each of the three reads answers 200 for an ID that exists and 404 for a well-formed one that does not.
- A check only looks at the status of the answer: a collection whose status is `DELETED` and a storage that is not active pass. The collections in `collections["remove"]` are not checked, because one that does not exist is already a warning.
- `files["change"]` with a `path` changes the file record only. Its file set keeps its `name` and `base_dir`, and no bytes are moved.
- `files["remove"]` removes the file record only: never the media, and the file set stays, also when it is left empty (tested 2026-12-10 in the NSA DEMO domain: the bytes of a real file were still downloadable 95 seconds after its file record was deleted, and the file set stayed listed).
- `file_sets["remove"]` keeps the media by default: the file set and its file records are gone for good within seconds, and the media stays (tested).
- **WARNING: `delete_source=True` deletes the media of every file set in `file_sets["remove"]`.** The delete marks the file set `DELETED`, and the file set purge deletes the media within about 10 seconds (tested).
- Formats cannot be removed: deleting a format leaves its file sets active (tested), so that needs its own rules. Only a format's `name` can be changed.
- Metadata is merged by field: a field you give is replaced, the others keep their values, and a field given as `[]` is cleared (tested). A field the view does not have is dropped by iconik, which is a warning.
- An `external_id` and a `title` cannot be emptied, because `""` is the same as leaving it out. Only `title` is refused when blank: an `external_id`, a format `name`, and a file set `name` or `base_dir` made only of spaces are sent as given.
- Adding the asset to a collection it is already in is answered 2xx and is harmless (tested: two adds in a row both succeeded).
- Taking the asset out of a collection it is not in is a warning: iconik answers 204 to a removal and 404 to the second one (tested). A collection ID in `collections["remove"]` that does not exist gives that warning too: iconik answers 404, `Collection <id> doesn't exist` (tested).
- A storage ID that does not exist is answered 404 (tested), which fails the step. It is not checked first.
- No bytes are moved or uploaded, and no request is ever resent.

### `publish_asset(ik, *, asset_id=None, title=None, external_id=None, collection_id=None, files=None, metadata=None, clean_up_on_failure=False)`

Creates the asset when it does not exist yet and updates it when it does, so the same call can be run again. It takes what `create_asset` takes, plus `asset_id`.

```python
done = workflows.publish_asset(
    ik,
    title="Interview",
    files=[{"storage_id": storage_id, "path": "media/2026/interview.mov"}],
    metadata={"view_id": view_id, "values": {"Reporter": "Ada"}},
)
print(done.action, done.asset_id)  # "created" the first time, "updated" after that
```

Which asset is updated:

1. `asset_id` is given: that asset. The files are still looked up first. A file that has a file record on another asset and none on this one: `WorkflowError` at `find-the-file-records` with the kind `"files-on-another-asset"`, the other asset IDs in `error.asset_ids`, and the detail `the files are already on another asset: <those IDs>`, before anything is changed.
2. Otherwise each file is looked up by storage and path, exactly as `find_asset` does. No file record anywhere: a new asset is made, as `create_asset` makes it. File records on one asset: that asset is updated. File records on more than one asset: `WorkflowError` at `find-the-file-records` with the kind `"files-on-several-assets"`, the asset IDs in `error.asset_ids`, and the detail `the files are on more than one asset: <those IDs>`, before anything is changed.
3. No `asset_id` and no files: a new asset is made.

On an update, `title` and `external_id` replace the asset's, metadata is merged by field, the asset is added to `collection_id`, and only the files that have no file record on the asset yet are added. When there is nothing to change, the asset is only read, and that is a success. `title` is required unless `asset_id` is given.

It returns a `workflows.PublishResult`: a `Result` with one more field, `action`, which is `"created"` or `"updated"`. `file_set_ids` and `file_ids` have one entry per file, in the order of `files`, also after an update: the new ID of a file that was added, and for a file that was already on the asset the IDs of its first file record there, in iconik's order (an empty string if that record has none). `format_id` is then the format of the added files, or of the first file found on the asset when none was added. In a failed update the lists stop at the file that failed. In a `WorkflowError`, `file_index` is always a position in `files`, and `result.action` is `None` when the failure came while the files were looked up.

**Limits of `publish_asset`.** It is built from `find_asset`, `create_asset` and `update_asset`, so their limits hold too. None of this was tested against a live domain as a publish.

- Without files and without an `asset_id` it cannot recognise an existing asset: calling it twice that way makes two assets. An `external_id` or a title is never used to find an asset.
- Looking first and creating after cannot fully prevent duplicates: two publishes of the same new file running at the same time can both find nothing and both make an asset, and a file record made a moment ago may not be found for a second or so.
- The path match is exact: letter case, slash style and every character, as in `find_asset`.
- A file record with status `DELETED` is a match like any other. A file record that was removed is not: tested 2026-12-10 in the NSA DEMO domain, a file record removed with `update_asset`'s `files["remove"]` stops appearing in the path lookup within 3 seconds. Only a record whose status was set to `DELETED` by hand still matches.
- An asset that is deleted but not purged still owns its file records, so its files find it. The publish then fails at `read-the-asset` with `the asset is deleted` and changes nothing. It does not make a new asset beside the deleted one: both would point at the same media, and iconik's own purge of the deleted asset deletes that media. Purge it with `purge_asset` (which keeps the media) or restore it, then publish again.
- A file is never put on a second asset. With `asset_id` given, a file that has a file record on another asset and none on the asset given fails the publish before anything is changed, and the error's detail lists the other assets. Two assets pointing at the same media is unsafe: iconik's own purge of one deletes the media under the other. Free the file from the other asset first (`update_asset` with `file_sets["remove"]` removes its file set and file records there and keeps the media by default), or leave the file out. A file that is on the asset given and on another asset is left exactly as it is.
- Passing `asset_id` does not get past files that are on more than one asset, unless every file is on that asset already.
- A file that already has a file record on the asset is left exactly as it is: its `size` and `status` are not sent. Use `update_asset` with `files["change"]` for that.
- On an update, a `title` or `external_id` you give is sent every time, without comparing it with what the asset has.
- Nothing is ever removed: no file record, file set, collection membership or media. A file left out of `files` stays on the asset.
- `clean_up_on_failure` works only while a new asset is being made. A failed update is never cleaned up or undone.
- A new asset that failed without clean up before any of its files was registered, or that has no files, is not found by the next run, which makes another.
- The same file listed twice is looked up twice and, when it is missing, added twice.
- The checks of `create_asset` and `update_asset` are made once, by whichever of the two runs, after the files were looked up: they cost the same read calls and need the same permission to read views, collections and storages. On an update only the storages of the files that will be added are checked. A deleted collection or an inactive storage passes, as there.
- A failed publish can be run again when `error.safe_to_run_again` is `True`. On an update that is always, also after files were added (the next run finds them and does not add them again), with one exception: a file set that was left, or may have been left, without its file record.
- When `error.result.file_set_ids` is longer than `file_ids`, the last file set has no file record. The lookup searches file records, so the next run makes a file set for that file again. `error.safe_to_run_again` is then `False`.
- No request is ever resent.

### When an argument is wrong: `InputError`

Arguments are checked before any call to iconik. A wrong one raises `workflows.InputError`, a `ValueError`. Nothing was made, so there is nothing to clean up.

```python
try:
    workflows.create_asset(ik, title="Interview", files=[{"storage_id": storage_id, "path": "dir/"}])
except workflows.InputError as error:
    print(error.input)  # files[0].path
    print(error)        # files[0].path "dir/" has no file name
```

`error.input` names the argument the way you wrote it (`title`, `files[1].path`, `metadata.values.Reporter`, `include[0]`, `files.change[0].size`). `update_asset` called with nothing to change raises it with the message `nothing to update: give at least one of title, external_id, metadata, collections, formats, file_sets, files` and `asset_id` as its `input`. Only the first problem found is reported. An argument name that does not exist is a `TypeError`, as for any Python function.

### When a step fails: `WorkflowError`

A workflow stops at the first step that fails and raises `workflows.WorkflowError`:

| Attribute | Meaning |
|---|---|
| `step` | The step that failed, for example `"create-the-file-record"`. |
| `kind` | Why it failed. `"iconik-refused"`: iconik answered with an error status. `"no-answer"`: no answer arrived (network error, timeout); a create step may still have made its object. `"bad-answer"`: iconik answered 2xx with something that cannot be used. `"asset-is-deleted"`, `"files-on-several-assets"`, `"files-on-another-asset"`, `"file-records-still-listed"`: the workflow itself decided to stop. `"cancelled"`: only on a `WorkflowCancelled`, after Ctrl-C (see below). |
| `status` | The HTTP status iconik answered, also when the answer was not JSON, such as a 502 page. `None` for `"no-answer"` (`error.__cause__` is then the `httpx` error), for the workflow's own stops and for `"cancelled"`. |
| `detail` | The answer's body: decoded JSON, or the text when it is not JSON, or `None` when it is empty. With no answer, the error text. For `"bad-answer"` a fixed text such as `the answer has no id` or `the answer has no list of objects`; for the workflow's own stops their fixed text. |
| `file_index` | The position, from 0, of the entry being processed in the list `file_list` names. At `check-the-storage-exists`: the first entry that names the storage. `None` when the step works through no list. |
| `file_list` | `"files"` in `create_asset` and `publish_asset`; in `update_asset` the list the step was working through, such as `"file_sets.remove"`. `None` when `file_index` is `None`. |
| `file_path` | That file's path as you gave it, when `file_list` is `"files"` or `"files.add"`. Otherwise `None`. |
| `asset_ids` | The asset IDs the detail names, lower case and sorted, for `"files-on-several-assets"` and `"files-on-another-asset"`. Otherwise `[]`. |
| `result` | A `Result` with every ID made before the failure. For `read_asset`, a `ReadResult` with what was read before the failure. For `find_asset`, a `FindResult` whose `matches` is always empty, also when earlier pages were read. |
| `cleaned_up` | `True` when the half-made asset was deleted and purged. `False` when the clean up stopped, also when it stopped before the delete and left the asset in place. |
| `clean_up_stopped_at` | The clean up step that failed, when a clean up started and did not finish. `purge_asset` on `error.result.asset_id` finishes it, and keeps the media. Otherwise `None`. |
| `safe_to_run_again` | `True` when the same call can be made again without making anything twice. Always `True` for `purge_asset`, `read_asset` and `find_asset`. `create_asset`: only when nothing was made (a check failed, or iconik refused `create-the-asset`), or it was cleaned up. `update_asset`: `False` once a file set was made for `files["add"]`, or may have been. `publish_asset`: `True` while it was looking the files up; then as `create_asset` when it was making a new asset; on an update `False` only when a file set was left, or may have been left, without its file record (`result.file_set_ids` longer than `result.file_ids`, or `create-the-file-set` or `create-the-file-record` failed with a kind other than `"iconik-refused"`). |

```python
try:
    done = workflows.publish_asset(ik, title="Interview", files=files)
except workflows.WorkflowError as error:
    if error.kind in ("files-on-several-assets", "files-on-another-asset"):
        print("these assets already have the files:", error.asset_ids)
    elif error.safe_to_run_again and (error.kind == "no-answer" or (error.status or 0) >= 500):
        ...  # try again later
    raise
```

An answer whose body is cut off after its status arrived is `"no-answer"` with `status` `None` here, because `httpx` raises the read error itself; the Go and TypeScript libraries keep the status and report `"bad-answer"` or `"iconik-refused"`. For a create step `safe_to_run_again` is `False` either way when the cut answer was a 2xx; when it was not, it stays `False` here, where the others can say true.

**Ctrl-C: `WorkflowCancelled`.** A Ctrl-C during a call, or while a purge waits, raises `workflows.WorkflowCancelled`. It is a `KeyboardInterrupt` and not a `WorkflowError`, so `except WorkflowError` and `except Exception` do not catch it and a loop over many assets stops. It has every attribute of the table above, with the kind `"cancelled"` and `status` `None`, so you still get `error.result`; `error.__cause__` is the interrupt. With `clean_up_on_failure=True` the clean up runs first, with no time limit of its own, and `cleaned_up`, `clean_up_stopped_at` and `safe_to_run_again` say how it went. A second Ctrl-C stops the clean up, and the first `WorkflowCancelled` is still what is raised. A Ctrl-C during the clean up of a step that failed for another reason stops the clean up and is raised as a `WorkflowCancelled` too: its `step` is the clean up step and its `__cause__` is the `WorkflowError` of the step that failed.

```python
for asset_id in asset_ids:
    try:
        workflows.purge_asset(ik, asset_id)
    except workflows.WorkflowError as error:
        print("skipped:", error)  # Ctrl-C is not caught here: the loop stops
```

Known gap: an interrupt that lands after an answer arrives but before its ID is saved escapes as a bare `KeyboardInterrupt`. If that answer was `create-the-asset`, the asset is left behind with its ID lost and no clean up runs.

Changed since 2.6.0, where Ctrl-C came through as a bare `KeyboardInterrupt` at once, with no clean up.

`str(error)` says all of it in one line, so logging the message is enough:

```
create-the-file-set for files[1] "media/b.mov" failed with status 400: {"errors": ["..."]}; asset 6f1c... was left in place
```

Without `clean_up_on_failure=True`, clean up by hand, or keep the asset and fix it:

```python
try:
    made = workflows.create_asset(ik, title="Interview", files=files)
except workflows.WorkflowError as error:
    if error.kind == "no-answer" or (error.status or 0) >= 500:
        print("iconik did not answer or is having trouble, try again later:", error)
    if error.result.asset_id:  # None when create-the-asset failed or got no answer
        workflows.purge_asset(ik, error.result.asset_id)
    raise
```

With `clean_up_on_failure=True` the workflow does that purge itself and sets `error.cleaned_up`. The clean up always keeps the media: it takes the same four steps as `purge_asset` without `delete_source`. If the clean up fails too, the error raised is still the original one, `error.cleaned_up` is `False`, `error.clean_up_stopped_at` names the step it stopped at, and `error.result.warnings` holds a line such as `clean up failed at purge-the-asset with status 500`. When it fails at `remove-the-file-sets` or `confirm-the-file-sets-are-gone`, the asset is left in place, neither deleted nor purged.

Which step fails for a wrong ID: a view, a collection or a storage that does not exist fails its check (`check-the-view-exists`, `check-the-collection-exists`, `check-the-storage-exists`) before anything is made or changed.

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

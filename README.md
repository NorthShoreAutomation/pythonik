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

A workflow does one real task that takes several iconik calls. There are two: `create_asset` and `purge_asset`. Both take the friendly client.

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

workflows.purge_asset(ik, made.asset_id)
```

The first argument must be a `pythonik.friendly.Iconik`. The 1.x `PythonikClient` is refused with a `TypeError`.

### What version 1 does not do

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
| `clean_up_on_failure` | `True`: when a step fails, delete and purge the half-made asset before raising. Default `False`. |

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
| `steps_completed` | The names of the steps that succeeded, in the order they ran: `create-the-asset`, `create-the-format`, then `create-the-file-set` and `create-the-file-record` once per file, then `write-the-metadata`. Clean up steps (`delete-the-asset`, `purge-the-asset`) are listed too when they ran and succeeded. A failed step is never listed. |

### `purge_asset(ik, asset_id)`

It deletes the asset and then purges it. Deleting alone only marks the asset as deleted and leaves its formats, file sets and file records active. The purge removes them, a few seconds after the call returns. It returns a `Result` with only `asset_id` and `steps_completed` filled.

- An asset that is already deleted is still purged. iconik refuses the second delete with a 400, and the workflow carries on to the purge. `steps_completed` is then `["purge-the-asset"]`. So if a purge was interrupted, call it again.
- An asset that does not exist, or was already purged, raises `WorkflowError` at `delete-the-asset` with status 404.

### When an argument is wrong: `InputError`

Arguments are checked before any call to iconik. A wrong one raises `workflows.InputError`, a `ValueError`. Nothing was made, so there is nothing to clean up.

```python
try:
    workflows.create_asset(ik, title="Interview", files=[{"storage_id": storage_id, "path": "dir/"}])
except workflows.InputError as error:
    print(error.input)  # files[0].path
    print(error)        # files[0].path "dir/" has no file name
```

`error.input` names the argument the way you wrote it (`title`, `files[1].path`, `metadata.values.Reporter`). Only the first problem found is reported. An argument name that does not exist is a `TypeError`, as for any Python function.

### When a step fails: `WorkflowError`

A workflow stops at the first step that iconik does not answer with a 2xx status, or does not answer at all, and raises `workflows.WorkflowError`:

| Attribute | Meaning |
|---|---|
| `step` | The step that failed, for example `"create-the-file-record"`. |
| `status` | The HTTP status iconik answered, also when the answer was not JSON, such as a 502 page. `None` when no answer arrived at all (network error, timeout); `error.__cause__` is then the `httpx` error. |
| `detail` | The answer's body: decoded JSON, or the text when it is not JSON, or `None` when it is empty. With no answer, the error text. When a create step is answered 2xx without an `id` that is a non-empty string, it is `the answer has no id`. |
| `file_index` | The position in `files`, from 0, of the file being made when a file step failed. Otherwise `None`. `file_path` is that file's path. |
| `result` | A `Result` with every ID made before the failure. |
| `cleaned_up` | `True` when the half-made asset was deleted and purged. |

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

With `clean_up_on_failure=True` the workflow does that purge itself and sets `error.cleaned_up`. If the clean up fails too, the error raised is still the original one, `error.cleaned_up` is `False`, and `error.result.warnings` holds a line such as `clean up failed at purge-the-asset with status 500`.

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

# Changelog

## 2026-12-10 "Workflows: Update Asset and Publish Asset, Failure Kinds" - version 2.7.0

### Added
- Workflow `update_asset`: change any part of an asset in one call (asset fields, metadata, collections, format names, file sets, file records). Removals keep the media unless `delete_source` is true.
- Workflow `publish_asset`: creates the asset when it does not exist and updates it when it does, matched by `asset_id` or by its files' storage and path. Files that are on more than one asset stop it before any change.
- Every workflow failure now carries `kind` (who refused and why), `safe_to_run_again`, `asset_ids` and `clean_up_stopped_at`. Results of create, update and publish carry `metadata_not_saved`.
- create, update and publish check that the metadata view, the collection and the storages exist before the first change, so a wrong ID fails with nothing made.
- Cancelling a workflow is reported as kind `cancelled`, keeps the partial result, and still runs a clean-up that was asked for.
- 49 new iconik operations (rights management, SCIM configuration and SCIM v2, search backends), from iconik's API of 2026-12-10.

### Changed
- A failure's `status` is only set when iconik's answer was the failure. `purge-asset`'s "file records are still listed" failure had status 200 and now has none; the matching clean-up warning ends with the kind instead of "with status 200".
- `create-asset` makes a few read calls first, so the caller needs read permission on metadata views, collections and storages.
- A file's directory is registered and looked up without trailing `/` or `\`, as iconik stores it.

### Fixed
- A path with doubled backslashes, or a directory ending in a backslash, was not found again by `find-asset`, so it would have been registered a second time.

### Removed
- `post-nltf-parse` and `post-nltf-parse-v2`, which iconik removed.


- Python: Ctrl-C inside a workflow raises `WorkflowCancelled` (a `KeyboardInterrupt`) after any clean-up, with the partial result.

## 2026-12-09 "Purge Keeps Media, Read Asset and Find Asset" - version 2.6.0

### Fixed
- `purge_asset` and the `create_asset` clean-up no longer delete media from storage. iconik's asset purge deletes the real media of every file record, also media a record was only registered against. `purge_asset` now removes the file records with the media kept, confirms iconik no longer lists them, and only then deletes and purges the asset. If either safety step fails, nothing is deleted or purged. **Do not use 2.5.0 for this reason.**

### Added
- `read_asset` returns an asset with its formats, file sets, file records, storages, metadata and collections in one call. Proxies and keyframes on request.
- `find_asset` looks a file record up by storage and path. It escapes `*`, `?` and `\` in the file name, which iconik's name filter treats as wildcards.
- `purge_asset(..., delete_source=True)` deletes the media as well, which is what 2.5.0 did.

### Changed
- The default `purge_asset` needs permission to read and delete file records, and takes about 15 to 20 seconds longer, because it waits for iconik to drop the file records.

### Breaking
- `purge_asset` keeps the media unless `delete_source=True` is passed.

## 2026-12-08 "Workflows: Create Asset and Purge Asset" - version 2.5.0

### Added
- Workflows: one call that wraps several iconik calls. They live in `pythonik.workflows`.
- `create_asset` makes an asset with its format, file sets, file records, collection and metadata. It writes records only and does not upload any bytes.
- `purge_asset` deletes and purges an asset and its parts. It is safe to repeat.
- Inputs are checked before any call is made. A failure names the step and the file, and can clean up the half-made asset.

### Breaking
- None. Nothing was removed.

## 2026-12-07 "Spec Drift: 61 New Operations, Metadata Filling Moves to ML" - version 2.4.0

### Added
- 61 new friendly `Iconik` methods from iconik's live specs: **1062 operations, 1071 friendly methods** (was 1002/1011). New surface includes publication drafts and draft sync, bulk approval / reindex / delete-queue actions by search criteria, Dropbox storage OAuth and webhooks, imgproxy URLs for files and proxies, GCS multipart compose, face-recognition cleanup runs and decisions, metadata-filling state and playground runs, and OAuth client registration.
- 144 existing friendly methods accept new optional keyword arguments that iconik added (mostly indexing flags). Existing calls are unaffected.

### Breaking
- `get_publications_drafts_by_asset` is gone: iconik removed the endpoint upstream.
- Metadata filling moved from the transcode service to ml upstream. The nine friendly methods keep their names, but the endpoint modules and models are now under `pythonik.ml` instead of `pythonik.transcode`. Code importing them from `pythonik.transcode` must be updated.
- Keyword arguments iconik removed: `scroll` / `scroll_id` on `get_asset_segment`, `content_type` on `get_asset_segment_attachment`, `filename` on `post_transcoder_logs`, and `last_id` / `per_page` on `delete_asset_version_file_sets` and `delete_asset_versions_all_file_sets`.
- Seven `files` enum models were removed upstream (the `*MetadataFormat` and `*TemplateEngine` classes).

### Known issues
- The two new Dropbox GET operations (`get_storages_dropbox_oauth`, `get_storages_dropbox_webhook`) have no typed result, because iconik's spec declares their response with no body. The raw bytes are on the returned `Response.content`.

## 2026-10-12 "Spec Drift: Typed Search, 53 New Operations" - version 2.3.0

### Added
- 53 new operations from iconik's live specs (portals, publications, metadata-filling bulk proposals, search backends, natural search, and more): **1002 operations, 1011 friendly `Iconik` methods** (was 950/959).
- Typed models for the new search `anyOf` shapes (natural search results, NLTF filters).
- `Iconik.post_oauth_token` accepts optional `expires_in` and `authorization` (HTTP Basic client credentials).

### Breaking
- `delete_user_attributes` (settings) is gone — iconik removed the endpoint upstream.
- Search model renames: `NltfDisplayedFiltersFacets` / `NltfDisplayedFiltersFilters` are now `NltfDisplayedFiltersFacetsType0` / `NltfDisplayedFiltersFiltersType0`; `GetPingResponsePingV2PingGet` is now `PingResponse`. Code that imports these classes by name must be updated.

## 2025-06-26 "Asset Segments API Expansion" - version 1.15.0

### Added
- Added `get_segments` endpoint to `AssetSpec` to allow retrieving paginated lists of segments for an asset
- Implemented extensive query parameter support for filtering segments by time, type, status, etc.
- Added `SegmentDetailResponse` and `SegmentListResponse` models for rich segment API responses

### Technical Details
This release expands the SDK's segment handling capabilities by adding a `get_segments` endpoint that follows the Iconik API specification. The implementation supports comprehensive filtering and pagination options while maintaining backward compatibility with existing segment endpoints.

## 2025-06-06 "Search Response Model Improvements" - version 1.14.1

### Fixed
- Enhanced SearchResponse `Object` model to properly handle more fields returned by the Iconik API, including complex nested structures
### Technical Details
This patch improves the SDK's handling of search responses by gathering more fields from the Iconik API and properly deserializing them, especially the critical `_sort` field needed for pagination and consistent ordering. 

## 2025-06-04 "Search Enhancements & Field Model Fixes" - version 1.14.0

### Added
- Added search query parameters and corresponding tests to the search endpoint.

### Fixed
- Made `FieldResponse` model fields optional to prevent errors when API returns partial data.

## 2025-05-30 "Metadata Enhancements & SDK Improvements" - version 1.13.0

### Added
- Implemented `get_field(field_name: str)` method in `pythonik.specs.metadata.MetadataSpec` to retrieve a specific metadata field by its name.
- Added corresponding unit tests for `get_field` covering success (200), not found (404), and unauthorized (401) scenarios.
- Implemented `list_fields` method in `pythonik.specs.metadata.MetadataSpec` to retrieve a list of all metadata fields.
- Added corresponding unit tests for `list_fields` 
- Implemented methods for retrieving metadata for specific object types (e.g., assets, collections, segments) and generic object metadata retrieval in `MetadataSpec` (PR #78).

### Changed
- Updated `.gitignore` to include macOS-specific patterns (e.g., `.DS_Store`) for improved repository hygiene (PR #82).

### Fixed
- N/A

### Technical Details
This release introduces the ability to fetch individual metadata fields by name, adds comprehensive integration testing capabilities for metadata fields, and enhances object metadata retrieval. It also includes improvements to the development environment with an updated .gitignore.

## 2025-05-09 "IconikFieldType Update" - version 1.12.2

### Fixed
- Updated `IconikFieldType` enum with the exact field types supported by the Iconik API
- Added missing `string_exact` type and removed unsupported types

### Technical Details
This release updates the `IconikFieldType` enum to match the exact field types accepted by the Iconik API. The update ensures accurate field type validation when creating or updating metadata fields, preventing errors with field type validation.

## 2025-05-09 "ViewField Label Bugfix" - version 1.12.1

### Fixed
- Made `label` field optional in `ViewField` model to prevent errors when processing views with unlabeled fields
- Added test coverage to ensure views with missing labels are handled correctly

### Technical Details
This bugfix addresses an issue where the `ViewField` model in the metadata views module required a label for each field. In the Iconik API, the label field is actually optional, and this update ensures the SDK correctly handles fields without labels, preventing potential errors when processing API responses.

## 2025-05-08 "Metadata Field API Improvements & Bugfixes" - version 1.12.0

### Fixed
- Fixed validation errors in field creation and updating by changing the return type from `Field` to `FieldResponse` model

### Changed
- **Improved Metadata Field API (in `pythonik.specs.metadata.MetadataSpec`):**
  - Renamed `create_metadata_field()` to `create_field()` for more consistent naming
  - Renamed `update_metadata_field()` to `update_field()` for more consistent naming
  - Renamed `delete_metadata_field()` to `delete_field()` for more consistent naming
  - Return type now uses `FieldResponse` model instead of `Field` for more comprehensive metadata field information
  - Added backward compatibility aliases for the old method names (will be removed in a future version)
- **Testing:**
  - Updated all tests to use the new method names and return types
  - Added tests to verify backward compatibility aliases work correctly

### Technical Details
This update fixes validation errors that occurred when creating and updating metadata fields by correctly using the `FieldResponse` model instead of `Field`, making the API work as expected. It also improves the metadata field management API with more consistent method naming while maintaining backward compatibility through aliases. The `FieldResponse` model provides the proper structure for the API responses, and the backward compatibility aliases ensure existing code continues to work correctly.

## 2025-05-08 "Metadata Field Management & Type Safety" - version 1.11.0

### Added
- **Metadata Field Management (in `pythonik.specs.metadata.MetadataSpec`):**
  - `create_metadata_field()`: Added method to create new metadata fields.
  - `update_metadata_field()`: Added method to update existing metadata fields by name.
  - `delete_metadata_field()`: Added method to delete metadata fields by name.
- **Type Safety & Modeling (in `pythonik.models.metadata.fields`):**
  - Defined `IconikFieldType` Enum to represent all known metadata field types from the Iconik API.
  - Integrated `IconikFieldType` into `FieldCreate`, `FieldUpdate`, and `Field` Pydantic models for robust type validation and clarity.
- **Testing:**
  - Added comprehensive test coverage for metadata field type handling and new CRUD operations:
    - Parameterized test (`test_create_metadata_field_for_all_types`) for every defined `IconikFieldType`.
    - Test (`test_create_metadata_field_with_unknown_type_raises_validation_error`) for API returning unrecognized `field_type`.

### Technical Details
This update introduces full programmatic management of metadata fields, including creation, update, and deletion capabilities. A dedicated Enum (`IconikFieldType`) enhances type safety and developer experience when working with these fields. This Enum is integrated throughout the relevant Pydantic models and the new `MetadataSpec` methods. Comprehensive tests ensure correct handling of all defined field types, robust behavior against unknown types from the API, and functionality of the new CRUD operations.

## 2025-05-02 "Segment Deletion" - version 1.10.0

### Added
- Add segment deletion endpoints to `AssetSpec`:
  - `bulk_delete_segments()`: Delete multiple segments by ID or type using `DELETE /v1/assets/{asset_id}/segments/bulk/`.
  - `delete_segment()`: Delete a single segment by ID using `DELETE /v1/assets/{asset_id}/segments/{segment_id}/`.
- Add `BulkDeleteSegmentsBody` model for bulk deletion requests.
- Add test coverage for segment deletion operations.

### Technical Details
This update adds methods for deleting asset segments, both individually and in bulk. The implementation includes necessary Pydantic models for request bodies and corresponding unit tests to ensure functionality.

## 2025-04-11 "FileSet Archive Field & SDK Fixes" - version 1.9.5

### Added
- Added `is_archive` boolean field to `FileSet` model.
- Updated `FileSet` tests to cover `is_archive` field during creation, retrieval, and updates.

## 2025-01-29 "URL Formation Fix" - version 1.9.4

### Fixed
- Fixed URL formation in MetadataSpec to correctly handle base URLs by removing hardcoded API version
- Updated tests to verify correct URL patterns with alternate base URLs

## 2025-01-10 "Test Updates" - version 1.9.3

### Fixed
- Updated unit tests for version endpoints to correctly mock AssetVersionResponse model
- Fixed test assertions to match API response structure

## 2025-01-10 "BugFix" - version 1.9.2

### Fixed
- Fixed response model handling for version endpoints to use AssetVersionResponse:
  - `partial_update_version()`
  - `update_version()`

## 2025-01-10 "Version Management" - version 1.9.1

### Fixed
- Fixed return types for version endpoints to correctly return Response objects:
  - `partial_update_version()`
  - `update_version()`

## 2025-01-10 "Mersion" - version 1.9.0

### Added
- Add version update endpoints:
  - `partial_update_version()`: Partially update an asset version using PATCH
  - `update_version()`: Update an asset version using PUT
  - `promote_version()`: Promote a version to latest
- Add IN_PROGRESS status to Status enum
- Improve version model flexibility:
  - Make created_by_user_info and version_number optional
  - Change date_created to string type for better serialization

### Technical Details
This update enhances version management capabilities by adding endpoints for updating and promoting versions. The changes also improve model flexibility by making certain fields optional and using string-based date serialization for better compatibility.

## 2025-01-08 "Version-Specific Access" - version 1.8.0

### Added
- Add version-specific file, file set, and format endpoints:
  - `get_asset_files_by_version()`: Get files for a specific version
  - `get_asset_file_sets_by_version()`: Get file sets for a specific version
  - `get_asset_formats_by_version()`: Get formats for a specific version
- Add support for:
  - Pagination with `per_page` and `last_id`
  - Optional `file_count` for file sets
  - Optional URL generation control with `generate_signed_url`
  - Download link configuration with `content_disposition`
  - Role-based access validation (can_read_files/can_read_formats)

### Technical Details
This update adds comprehensive support for accessing files, file sets, and formats by version ID. The implementation provides granular control over URL generation and download behavior while maintaining proper role validation and error handling.

## 2025-01-10 "Missing Model Attribute" - version 1.7.1

### Changed

- add version_number to Version model


## 2025-01-10 "File & Format Management" - version 1.7.0

### Added
- Add comprehensive file and file set management endpoints:
  - `update_asset_file()`: Full update of asset files via PUT
  - `partial_update_asset_file()`: Partial update of asset files via PATCH
  - `update_asset_file_set()`: Full update of file sets via PUT
  - `partial_update_asset_file_set()`: Partial update of file sets via PATCH
- Add asset format management endpoints:
  - `update_asset_format()`: Full update of formats via PUT
  - `partial_update_asset_format()`: Partial update of formats via PATCH
- Add support for:
  - FileCreate, FileSetCreate, and FormatCreate model inputs
  - Raw dictionary inputs
  - Configurable default value exclusion
  - Role-based access validation
- Add comprehensive test coverage for all file and format operations

### Technical Details
This update completes both the file and format management capabilities by adding update operations for files, file sets, and formats. The implementation maintains consistency with existing patterns, supporting both model and dictionary inputs while ensuring proper role validation and error handling.

## 2025-01-05 "Asset Management" - version 1.6.0

### Added
- Add single asset deletion endpoint:
  - New `delete()` method in `AssetSpec` class
  - Support for DELETE /v1/assets/{asset_id}/ endpoint
  - Role-based access control (requires can_delete_assets)
- Add test coverage for asset deletion operations

### Technical Details
This update adds support for deleting individual assets via the Iconik API. The implementation follows REST best practices with proper status code handling and role-based access control. This complements the existing bulk deletion functionality.

## 2024-12-24 "Alternative Environments" - version 1.5.0

### Added
- Add configurable base URL support:
  - New `base_url` parameter in `PythonikClient` constructor
  - Support for AWS Iconik deployments
  - Support for custom Iconik deployments
- Propagate base URL through all spec classes
- Add documentation for connecting to different Iconik environments

### Technical Details
This update enables connecting to different Iconik environments by making the base URL configurable. The implementation maintains consistent client behavior across all API operations while allowing flexibility in the target environment. This is particularly useful for AWS Iconik deployments.

## 2024-12-20 "View Management" - version 1.4.0

### Added
- Add comprehensive view management functionality:
  - `create_view()` for creating new metadata views
  - `get_views()` for listing all views
  - `update_view()` for partial view updates
  - `replace_view()` for full view replacements
  - `delete_view()` for removing views
- Add view-related models:
  - `ViewResponse` and `ViewListResponse` for API responses
  - `ViewField` and `ViewOption` for view configuration
  - `CreateViewRequest` and `UpdateViewRequest` for mutations
- Add comprehensive test coverage for all view operations

### Technical Details
This update introduces complete metadata view management capabilities, allowing programmatic control over view creation, modification, and deletion. The implementation supports both Pydantic models and raw dictionaries as inputs, maintaining consistency with existing API patterns. 

## 2024-12-12 "Standardize" - version 1.3.0

### Changed
- Refactor specs to improve type hints and standardize method signatures
- Add `Union[Model, Dict[str, Any]]` type hints to allow both Pydantic models and raw dicts
- Introduce `_prepare_model_data` helper method to standardize model/dict handling
- Improve docstrings with consistent Args/Returns sections
- Add `**kwargs` propagation to all API methods
- Make `exclude_defaults` parameter consistently typed as `bool`
- Standardize error handling and response parsing

### Technical Details
This update focuses on refactoring the codebase to enhance type safety and consistency across method signatures, improving both maintainability and readability. The changes provide greater flexibility by allowing developers to either pre-instantiate Pydantic models or pass raw dictionaries directly to API methods, streamlining integration patterns based on their specific needs.

## 2024-12-10 "Metadata Mastery" - version 1.2.0

### Added
- Add `put_metadata_direct()` method for fast, admin-level metadata updates
- Add comprehensive test suite for metadata direct updates including error cases (400, 401, 403, 404)
- Add documentation for direct metadata operations in `METADATA.md`

### Changed
- Improved docstring for `put_metadata_direct()` to clarify admin-only access and error cases

### Technical Details
Introduced a new admin-level API endpoint for direct metadata updates that bypasses view validation for improved performance. This method should be used with caution as it can modify metadata even if the target object doesn't exist. 

## 2024-12-05 "Content Contentment" - version 1.1.0

### Added
- Add `add_content()` method to collections API for adding assets to collections
- Add `AddContentResponse` model for handling collection content addition responses
- Add tests for collection content addition functionality

### Changed
- Update collection content handling to use proper object type enums

## 2024-11-25 "Exclusion Delusion" - version 1.0.2

### Fixed
- Remove default values from FileCreate model to prevent serialization issues with `model_dump(exclude_defaults=True)`
- Fields `type` and `status` are now required parameters without defaults
- Updated tests to explicitly set these required fields

### Technical Details
Worked around a Pydantic behavior where fields with default values would be excluded from serialization when using `model_dump(exclude_defaults=True)`, even when explicitly set.

## 2024-11-15 "Deprecation Emancipation" - version 1.0.1

### Changed
- Deprecated `get_asset_file_sets()` in favor of `get_asset_file_set_files()`
- Renamed `GET_ASSETS_FILE_SET_PATH` to `GET_ASSETS_FILE_SETS_PATH` for better URL path consistency
- Updated related test cases to match new method names

Note: Previous functionality remains available but will display deprecation warnings

## 2024-11-15 "filesets, more like files am i right? No? cool... cool... " - version 1.0.0

### Changed
- Renamed `GET_ASSETS_FILE_SET_PATH` to `GET_ASSETS_FILE_SETS_PATH` for better URL path consistency
- Renamed `get_asset_file_sets()` method to `get_asset_file_set_files()` to better reflect its purpose
- BACKWARDS INCOMPATIBLE CHANGE: `get_asset_file_sets()` is removed, use `get_asset_file_set_files()` instead
- Simplified docstring for file set retrieval endpoint
- Updated related test cases to match new method names

## 2024-11-14 "You want some, you lose some" - version 0.9.0

### Added
- Add collections API endpoints to asset spec
- Add bulk & permanent delete operations
- Add collection endpoints and models

### Fixed
- Fix incorrect path name for object metadata view mutations 
- Fix metadata field type to support multiple formats (changed to Any type)

### Changed
- Update metadata field types to be more flexible, supporting boolean, integer, and list values

## 2024-11-11 "Accidents Happen" - version 0.8.0

### Changed
- No substantial changes, just a version bump

## 2024-11-08 "Croissant" - version 0.7.0

### Added
- Add asset version creation endpoints:
  - Create new versions of existing assets (/v1/assets/{asset_id}/versions/)
  - Create versions from other assets (/v1/assets/{asset_id}/versions/from/assets/{source_asset_id}/)
- Add comprehensive version models:
  - `AssetVersionCreate` for basic version creation
  - `AssetVersionFromAssetCreate` for cross-asset version creation
  - `AssetVersionResponse` for version creation responses
- Add support for version creation with:
  - Metadata copying
  - Segment copying with type filtering
  - Source version specification
- Add proper handling of 200+ status codes for async version operations

### Changed
- Update AssetSpec to include version-related endpoints and models
- Improve type hints and documentation for version creation methods

## 2024-11-07 "rm -rf" - version 0.6.3

### Added
- Add DELETE endpoint for asset file sets (/v1/assets/{asset_id}/file_sets/{file_set_id}/)
- Add delete_asset_file_set method with dual response handling:
  - 200: Returns FileSet model when file set is marked as deleted
  - 204: Returns empty response when immediate deletion occurs
  - Includes status code conditional logic and optional keep_source parameter support

### Changed
- Fix file path variable names and add tests

## 2024-11-06 "No Time Like the Prune-sent" - version 0.6.2

### Added
- Add DELETE endpoint for asset file entries (/v1/assets/{asset_id}/files/{file_id}/)

### Changed
- Improved code examples in README.md

## 2024-11-05 "PyPi Public Release" - version 0.6.1

### Changed
- Updated package distribution name to `nsa-pythonik` for PyPI publishing
- Updated installation instructions in README.md
- Note: Internal imports remain unchanged, still using `from pythonik import ...`

## 2024-11-05 "Public Metamorphosis" - version 0.6.0

### Added

- Add ability to update sub-object metadata for segments (Brant Goddard)

## 2024-09-09

- Merge branch 'feature/proxy-placeholder-workflow' into 'main' (Brant Goddard)

## 2024-09-08

- Add additional proxy endpoints (Prince Duepa)

## 2024-09-02

- Add ability to create asset proxy (Prince Duepa)

## 2024-08-19

- Merge branch 'feature/asset-spec-updates' into 'main' (Brant Goddard)

## 2024-08-19

- Fix date serializer (Giovann Wah)

## 2024-08-19

- Update assets create model to allow a placeholder to be created with only a title (Giovann Wah)

## 2024-07-26

- Merge branch 'bugfix/correct-fileset-url' into 'main' (Brandon Dedolph)

## 2024-07-26

- Fix file set url (Prince Duepa)

## 2024-07-16

- Merge branch 'feature/placeholder-asset-workflow' into 'main' (Brandon Dedolph)

## 2024-07-16

- Add endpoints to facilitate placeholder asset workflow (Prince Duepa)

## 2024-06-18

- Merge branch 'AKMV3-2301-pythonik-update-marker' into 'main' (Brant Goddard)

## 2024-06-18

- bugfix: missing segment id, pushing (brant)

## 2024-06-18

- add create, update, partial update to segments (brant)

## 2023-11-29

- add storages (brant)

## 2023-11-28

- fix bug, add get proxies instead (brant)

## 2023-11-28

- attempt to add get proxy by asset id only (brant)

## 2023-11-23

- fix typo (brant)

## 2023-11-23

- add getting files add test for getting files (brant)

## 2023-10-27

- bugfix, updating jobs to use patch instead of put (brant)

## 2023-10-27

- modify intercept 404 to use ViewMetadataModel (brant)

## 2023-10-26

- add intercept 404 (brant)

## 2023-10-26

- fix minor typo (brant)

## 2023-10-26

- fix search models (brant)

## 2023-10-25

- add optional metadata response (brant)

## 2023-10-25

- fix search spec server add exclude defaults add json body (brant)

## 2023-10-25

- change to response.ok instead of 200 check (brant)

## 2023-10-25

- add exclude defaults to jobs (brant)

## 2023-10-25

- removed id from job body (brant)

## 2023-10-25

- fix jobs missing job id fix jobs needing to be a put (brant)

## 2023-10-25

- add jobs create and update (brant)

## 2023-10-25

- update search response model to be more accurrate (brant)

## 2023-10-25

- fix broken metadata values (brant)

## 2023-10-25

- updating view models to be more accurate (brant)

## 2023-10-25

- removed metadata model and removed metadatum model (brant)

## 2023-10-25

- fix format defaults (brant)

## 2023-10-25

- add format model change old format model to formats (brant)

## 2023-10-25

- add get asset format fix bug wrong asset format path (brant)

## 2023-10-24

- readme changes (brant)

## 2023-10-24

- readme changes (brant)

## 2023-10-24

- pipeline changes (brant)

## 2023-10-24

- adding release (brant)

## 2023-10-24

- for now changing version to 0.0.0 (brant)

## 2023-10-24

- more gitlab changes (brant)

## 2023-10-24

- move build command to build stage (brant)

## 2023-10-24

- attempt to get package into this projects packages (brant)

## 2023-10-24

- pipeline changes (brant)

## 2023-10-24

- ci/cd change (brant)

## 2023-10-24

- testing ci/cd builds (brant)

## 2023-10-24

- add cleanup add search add readme changes (brant)

## 2023-10-23

- add metadata spec add put method add update metadata add get asset metadata view add more tests (brant)

## 2023-10-23

- add getting asset formats (brant)

## 2023-10-20

- clean up tests (brant)

## 2023-10-20

- add refactor add tests add files spec (brant)

## 2023-10-19

- add project scaffold example usage asset spec get asset (brant)

## 2023-10-18

- add initial dependencies (brant)

## 2023-10-18

- update readme (brant)

## 2023-10-18

- Initial commit (Brant Goddard)
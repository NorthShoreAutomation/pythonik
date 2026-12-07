from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.publication_draft_object_schema_status import (
    PublicationDraftObjectSchemaStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_publication_job_thumbnail_keyframe_schema import (
        CreatePublicationJobThumbnailKeyframeSchema,
    )
    from ..models.publication_draft_destination_schema import (
        PublicationDraftDestinationSchema,
    )
    from ..models.publication_draft_object_schema_metadata_type_0 import (
        PublicationDraftObjectSchemaMetadataType0,
    )
    from ..models.publication_template import PublicationTemplate


T = TypeVar("T", bound="PublicationDraftObjectSchema")


@_attrs_define
class PublicationDraftObjectSchema:
    """
    Attributes:
        asset_id (UUID):
        clip_id (int | None | Unset):
        created_by_user (None | Unset | UUID):
        date_created (datetime.datetime | None | Unset):
        date_modified (datetime.datetime | None | Unset):
        destinations (list[PublicationDraftDestinationSchema] | None | Unset):
        id (None | Unset | UUID):
        metadata (None | PublicationDraftObjectSchemaMetadataType0 | Unset):
        status (None | PublicationDraftObjectSchemaStatus | Unset):
        template (None | PublicationTemplate | Unset):
        thumbnail (CreatePublicationJobThumbnailKeyframeSchema | None | Unset):
        thumbnail_url (None | str | Unset):
        title (None | str | Unset):
        updated_by_user (None | Unset | UUID):
    """

    asset_id: UUID
    clip_id: int | None | Unset = UNSET
    created_by_user: None | Unset | UUID = UNSET
    date_created: datetime.datetime | None | Unset = UNSET
    date_modified: datetime.datetime | None | Unset = UNSET
    destinations: list[PublicationDraftDestinationSchema] | None | Unset = UNSET
    id: None | Unset | UUID = UNSET
    metadata: None | PublicationDraftObjectSchemaMetadataType0 | Unset = UNSET
    status: None | PublicationDraftObjectSchemaStatus | Unset = UNSET
    template: None | PublicationTemplate | Unset = UNSET
    thumbnail: CreatePublicationJobThumbnailKeyframeSchema | None | Unset = UNSET
    thumbnail_url: None | str | Unset = UNSET
    title: None | str | Unset = UNSET
    updated_by_user: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_publication_job_thumbnail_keyframe_schema import (
            CreatePublicationJobThumbnailKeyframeSchema,
        )
        from ..models.publication_draft_object_schema_metadata_type_0 import (
            PublicationDraftObjectSchemaMetadataType0,
        )
        from ..models.publication_template import PublicationTemplate

        asset_id = str(self.asset_id)

        clip_id: int | None | Unset
        if isinstance(self.clip_id, Unset):
            clip_id = UNSET
        else:
            clip_id = self.clip_id

        created_by_user: None | str | Unset
        if isinstance(self.created_by_user, Unset):
            created_by_user = UNSET
        elif isinstance(self.created_by_user, UUID):
            created_by_user = str(self.created_by_user)
        else:
            created_by_user = self.created_by_user

        date_created: None | str | Unset
        if isinstance(self.date_created, Unset):
            date_created = UNSET
        elif isinstance(self.date_created, datetime.datetime):
            date_created = self.date_created.isoformat()
        else:
            date_created = self.date_created

        date_modified: None | str | Unset
        if isinstance(self.date_modified, Unset):
            date_modified = UNSET
        elif isinstance(self.date_modified, datetime.datetime):
            date_modified = self.date_modified.isoformat()
        else:
            date_modified = self.date_modified

        destinations: list[dict[str, Any]] | None | Unset
        if isinstance(self.destinations, Unset):
            destinations = UNSET
        elif isinstance(self.destinations, list):
            destinations = []
            for destinations_type_0_item_data in self.destinations:
                destinations_type_0_item = destinations_type_0_item_data.to_dict()
                destinations.append(destinations_type_0_item)

        else:
            destinations = self.destinations

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, PublicationDraftObjectSchemaMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, PublicationDraftObjectSchemaStatus):
            status = self.status.value
        else:
            status = self.status

        template: dict[str, Any] | None | Unset
        if isinstance(self.template, Unset):
            template = UNSET
        elif isinstance(self.template, PublicationTemplate):
            template = self.template.to_dict()
        else:
            template = self.template

        thumbnail: dict[str, Any] | None | Unset
        if isinstance(self.thumbnail, Unset):
            thumbnail = UNSET
        elif isinstance(self.thumbnail, CreatePublicationJobThumbnailKeyframeSchema):
            thumbnail = self.thumbnail.to_dict()
        else:
            thumbnail = self.thumbnail

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
            thumbnail_url = self.thumbnail_url

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        updated_by_user: None | str | Unset
        if isinstance(self.updated_by_user, Unset):
            updated_by_user = UNSET
        elif isinstance(self.updated_by_user, UUID):
            updated_by_user = str(self.updated_by_user)
        else:
            updated_by_user = self.updated_by_user

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "asset_id": asset_id,
            }
        )
        if clip_id is not UNSET:
            field_dict["clip_id"] = clip_id
        if created_by_user is not UNSET:
            field_dict["created_by_user"] = created_by_user
        if date_created is not UNSET:
            field_dict["date_created"] = date_created
        if date_modified is not UNSET:
            field_dict["date_modified"] = date_modified
        if destinations is not UNSET:
            field_dict["destinations"] = destinations
        if id is not UNSET:
            field_dict["id"] = id
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if status is not UNSET:
            field_dict["status"] = status
        if template is not UNSET:
            field_dict["template"] = template
        if thumbnail is not UNSET:
            field_dict["thumbnail"] = thumbnail
        if thumbnail_url is not UNSET:
            field_dict["thumbnail_url"] = thumbnail_url
        if title is not UNSET:
            field_dict["title"] = title
        if updated_by_user is not UNSET:
            field_dict["updated_by_user"] = updated_by_user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_publication_job_thumbnail_keyframe_schema import (
            CreatePublicationJobThumbnailKeyframeSchema,
        )
        from ..models.publication_draft_destination_schema import (
            PublicationDraftDestinationSchema,
        )
        from ..models.publication_draft_object_schema_metadata_type_0 import (
            PublicationDraftObjectSchemaMetadataType0,
        )
        from ..models.publication_template import PublicationTemplate

        d = dict(src_dict)
        asset_id = UUID(d.pop("asset_id"))

        def _parse_clip_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        clip_id = _parse_clip_id(d.pop("clip_id", UNSET))

        def _parse_created_by_user(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_user_type_0 = UUID(data)

                return created_by_user_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        created_by_user = _parse_created_by_user(d.pop("created_by_user", UNSET))

        def _parse_date_created(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_created_type_0 = datetime.datetime.fromisoformat(data)

                return date_created_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_created = _parse_date_created(d.pop("date_created", UNSET))

        def _parse_date_modified(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_modified_type_0 = datetime.datetime.fromisoformat(data)

                return date_modified_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_modified = _parse_date_modified(d.pop("date_modified", UNSET))

        def _parse_destinations(
            data: object,
        ) -> list[PublicationDraftDestinationSchema] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                destinations_type_0 = []
                _destinations_type_0 = data
                for destinations_type_0_item_data in _destinations_type_0:
                    destinations_type_0_item = (
                        PublicationDraftDestinationSchema.from_dict(
                            destinations_type_0_item_data
                        )
                    )

                    destinations_type_0.append(destinations_type_0_item)

                return destinations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PublicationDraftDestinationSchema] | None | Unset, data)

        destinations = _parse_destinations(d.pop("destinations", UNSET))

        def _parse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)

                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_metadata(
            data: object,
        ) -> None | PublicationDraftObjectSchemaMetadataType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = PublicationDraftObjectSchemaMetadataType0.from_dict(
                    data
                )

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PublicationDraftObjectSchemaMetadataType0 | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_status(
            data: object,
        ) -> None | PublicationDraftObjectSchemaStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = PublicationDraftObjectSchemaStatus(data)

                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PublicationDraftObjectSchemaStatus | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_template(data: object) -> None | PublicationTemplate | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                template_type_1 = PublicationTemplate.from_dict(data)

                return template_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PublicationTemplate | Unset, data)

        template = _parse_template(d.pop("template", UNSET))

        def _parse_thumbnail(
            data: object,
        ) -> CreatePublicationJobThumbnailKeyframeSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                thumbnail_type_0 = (
                    CreatePublicationJobThumbnailKeyframeSchema.from_dict(data)
                )

                return thumbnail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreatePublicationJobThumbnailKeyframeSchema | None | Unset, data
            )

        thumbnail = _parse_thumbnail(d.pop("thumbnail", UNSET))

        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnail_url", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_updated_by_user(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_by_user_type_0 = UUID(data)

                return updated_by_user_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        updated_by_user = _parse_updated_by_user(d.pop("updated_by_user", UNSET))

        publication_draft_object_schema = cls(
            asset_id=asset_id,
            clip_id=clip_id,
            created_by_user=created_by_user,
            date_created=date_created,
            date_modified=date_modified,
            destinations=destinations,
            id=id,
            metadata=metadata,
            status=status,
            template=template,
            thumbnail=thumbnail,
            thumbnail_url=thumbnail_url,
            title=title,
            updated_by_user=updated_by_user,
        )

        publication_draft_object_schema.additional_properties = d
        return publication_draft_object_schema

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

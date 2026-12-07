from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.publication_drafts_query_params_schema_status_type_0_item import (
    PublicationDraftsQueryParamsSchemaStatusType0Item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PublicationDraftsQueryParamsSchema")


@_attrs_define
class PublicationDraftsQueryParamsSchema:
    """
    Attributes:
        asset_id (list[UUID] | None | Unset): Filter by asset_id
        clip_id (list[int] | None | Unset): Filter by clip_id
        created_by_user (list[UUID] | None | Unset): Filter by created_by_user
        date_created (None | str | Unset): Filter by date_created as `<start>;<end>` (ISO8601, epoch millis or date math
            such as `now-7d/d`; `*` for an open end). Times are UTC.
        date_modified (None | str | Unset): Filter by date_modified as `<start>;<end>` (ISO8601, epoch millis or date
            math such as `now-7d/d`; `*` for an open end). Times are UTC.
        destination_id (list[str] | None | Unset): Filter by the id of a destination
        page (int | None | Unset): Which page number to fetch Default: 1.
        per_page (int | None | Unset): The number of items for each page Default: 10.
        query (None | str | Unset): Free text search over the draft title, with wildcard (`*`) support
        sort (None | str | Unset): A comma separated list of fieldnames with order (asc/desc)
        status (list[PublicationDraftsQueryParamsSchemaStatusType0Item] | None | Unset): Filter by status (DRAFT,
            PUBLISHED)
        template_id (list[str] | None | Unset): Filter by template_id
        updated_by_user (list[UUID] | None | Unset): Filter by updated_by_user
    """

    asset_id: list[UUID] | None | Unset = UNSET
    clip_id: list[int] | None | Unset = UNSET
    created_by_user: list[UUID] | None | Unset = UNSET
    date_created: None | str | Unset = UNSET
    date_modified: None | str | Unset = UNSET
    destination_id: list[str] | None | Unset = UNSET
    page: int | None | Unset = 1
    per_page: int | None | Unset = 10
    query: None | str | Unset = UNSET
    sort: None | str | Unset = UNSET
    status: list[PublicationDraftsQueryParamsSchemaStatusType0Item] | None | Unset = (
        UNSET
    )
    template_id: list[str] | None | Unset = UNSET
    updated_by_user: list[UUID] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asset_id: list[str] | None | Unset
        if isinstance(self.asset_id, Unset):
            asset_id = UNSET
        elif isinstance(self.asset_id, list):
            asset_id = []
            for asset_id_type_0_item_data in self.asset_id:
                asset_id_type_0_item = str(asset_id_type_0_item_data)
                asset_id.append(asset_id_type_0_item)

        else:
            asset_id = self.asset_id

        clip_id: list[int] | None | Unset
        if isinstance(self.clip_id, Unset):
            clip_id = UNSET
        elif isinstance(self.clip_id, list):
            clip_id = self.clip_id

        else:
            clip_id = self.clip_id

        created_by_user: list[str] | None | Unset
        if isinstance(self.created_by_user, Unset):
            created_by_user = UNSET
        elif isinstance(self.created_by_user, list):
            created_by_user = []
            for created_by_user_type_0_item_data in self.created_by_user:
                created_by_user_type_0_item = str(created_by_user_type_0_item_data)
                created_by_user.append(created_by_user_type_0_item)

        else:
            created_by_user = self.created_by_user

        date_created: None | str | Unset
        if isinstance(self.date_created, Unset):
            date_created = UNSET
        else:
            date_created = self.date_created

        date_modified: None | str | Unset
        if isinstance(self.date_modified, Unset):
            date_modified = UNSET
        else:
            date_modified = self.date_modified

        destination_id: list[str] | None | Unset
        if isinstance(self.destination_id, Unset):
            destination_id = UNSET
        elif isinstance(self.destination_id, list):
            destination_id = self.destination_id

        else:
            destination_id = self.destination_id

        page: int | None | Unset
        if isinstance(self.page, Unset):
            page = UNSET
        else:
            page = self.page

        per_page: int | None | Unset
        if isinstance(self.per_page, Unset):
            per_page = UNSET
        else:
            per_page = self.per_page

        query: None | str | Unset
        if isinstance(self.query, Unset):
            query = UNSET
        else:
            query = self.query

        sort: None | str | Unset
        if isinstance(self.sort, Unset):
            sort = UNSET
        else:
            sort = self.sort

        status: list[str] | None | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, list):
            status = []
            for status_type_0_item_data in self.status:
                status_type_0_item = status_type_0_item_data.value
                status.append(status_type_0_item)

        else:
            status = self.status

        template_id: list[str] | None | Unset
        if isinstance(self.template_id, Unset):
            template_id = UNSET
        elif isinstance(self.template_id, list):
            template_id = self.template_id

        else:
            template_id = self.template_id

        updated_by_user: list[str] | None | Unset
        if isinstance(self.updated_by_user, Unset):
            updated_by_user = UNSET
        elif isinstance(self.updated_by_user, list):
            updated_by_user = []
            for updated_by_user_type_0_item_data in self.updated_by_user:
                updated_by_user_type_0_item = str(updated_by_user_type_0_item_data)
                updated_by_user.append(updated_by_user_type_0_item)

        else:
            updated_by_user = self.updated_by_user

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if asset_id is not UNSET:
            field_dict["asset_id"] = asset_id
        if clip_id is not UNSET:
            field_dict["clip_id"] = clip_id
        if created_by_user is not UNSET:
            field_dict["created_by_user"] = created_by_user
        if date_created is not UNSET:
            field_dict["date_created"] = date_created
        if date_modified is not UNSET:
            field_dict["date_modified"] = date_modified
        if destination_id is not UNSET:
            field_dict["destination_id"] = destination_id
        if page is not UNSET:
            field_dict["page"] = page
        if per_page is not UNSET:
            field_dict["per_page"] = per_page
        if query is not UNSET:
            field_dict["query"] = query
        if sort is not UNSET:
            field_dict["sort"] = sort
        if status is not UNSET:
            field_dict["status"] = status
        if template_id is not UNSET:
            field_dict["template_id"] = template_id
        if updated_by_user is not UNSET:
            field_dict["updated_by_user"] = updated_by_user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_asset_id(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                asset_id_type_0 = []
                _asset_id_type_0 = data
                for asset_id_type_0_item_data in _asset_id_type_0:
                    asset_id_type_0_item = UUID(asset_id_type_0_item_data)

                    asset_id_type_0.append(asset_id_type_0_item)

                return asset_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        asset_id = _parse_asset_id(d.pop("asset_id", UNSET))

        def _parse_clip_id(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                clip_id_type_0 = cast(list[int], data)

                return clip_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        clip_id = _parse_clip_id(d.pop("clip_id", UNSET))

        def _parse_created_by_user(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                created_by_user_type_0 = []
                _created_by_user_type_0 = data
                for created_by_user_type_0_item_data in _created_by_user_type_0:
                    created_by_user_type_0_item = UUID(created_by_user_type_0_item_data)

                    created_by_user_type_0.append(created_by_user_type_0_item)

                return created_by_user_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        created_by_user = _parse_created_by_user(d.pop("created_by_user", UNSET))

        def _parse_date_created(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date_created = _parse_date_created(d.pop("date_created", UNSET))

        def _parse_date_modified(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date_modified = _parse_date_modified(d.pop("date_modified", UNSET))

        def _parse_destination_id(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                destination_id_type_0 = cast(list[str], data)

                return destination_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        destination_id = _parse_destination_id(d.pop("destination_id", UNSET))

        def _parse_page(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        page = _parse_page(d.pop("page", UNSET))

        def _parse_per_page(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        per_page = _parse_per_page(d.pop("per_page", UNSET))

        def _parse_query(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        query = _parse_query(d.pop("query", UNSET))

        def _parse_sort(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sort = _parse_sort(d.pop("sort", UNSET))

        def _parse_status(
            data: object,
        ) -> list[PublicationDraftsQueryParamsSchemaStatusType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                status_type_0 = []
                _status_type_0 = data
                for status_type_0_item_data in _status_type_0:
                    status_type_0_item = (
                        PublicationDraftsQueryParamsSchemaStatusType0Item(
                            status_type_0_item_data
                        )
                    )

                    status_type_0.append(status_type_0_item)

                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[PublicationDraftsQueryParamsSchemaStatusType0Item] | None | Unset,
                data,
            )

        status = _parse_status(d.pop("status", UNSET))

        def _parse_template_id(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                template_id_type_0 = cast(list[str], data)

                return template_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        template_id = _parse_template_id(d.pop("template_id", UNSET))

        def _parse_updated_by_user(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                updated_by_user_type_0 = []
                _updated_by_user_type_0 = data
                for updated_by_user_type_0_item_data in _updated_by_user_type_0:
                    updated_by_user_type_0_item = UUID(updated_by_user_type_0_item_data)

                    updated_by_user_type_0.append(updated_by_user_type_0_item)

                return updated_by_user_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        updated_by_user = _parse_updated_by_user(d.pop("updated_by_user", UNSET))

        publication_drafts_query_params_schema = cls(
            asset_id=asset_id,
            clip_id=clip_id,
            created_by_user=created_by_user,
            date_created=date_created,
            date_modified=date_modified,
            destination_id=destination_id,
            page=page,
            per_page=per_page,
            query=query,
            sort=sort,
            status=status,
            template_id=template_id,
            updated_by_user=updated_by_user,
        )

        publication_drafts_query_params_schema.additional_properties = d
        return publication_drafts_query_params_schema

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

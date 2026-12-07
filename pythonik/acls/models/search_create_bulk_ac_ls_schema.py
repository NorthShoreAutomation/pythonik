from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.search_create_bulk_ac_ls_schema_mode import SearchCreateBulkACLsSchemaMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.search_create_bulk_ac_ls_schema_search_criteria import (
        SearchCreateBulkACLsSchemaSearchCriteria,
    )


T = TypeVar("T", bound="SearchCreateBulkACLsSchema")


@_attrs_define
class SearchCreateBulkACLsSchema:
    """
    Attributes:
        include_assets (bool):
        include_collections (bool):
        permissions (list[str]):
        search_criteria (SearchCreateBulkACLsSchemaSearchCriteria):
        group_ids (list[UUID] | None | Unset):
        mode (None | SearchCreateBulkACLsSchemaMode | Unset):
        user_ids (list[UUID] | None | Unset):
    """

    include_assets: bool
    include_collections: bool
    permissions: list[str]
    search_criteria: SearchCreateBulkACLsSchemaSearchCriteria
    group_ids: list[UUID] | None | Unset = UNSET
    mode: None | SearchCreateBulkACLsSchemaMode | Unset = UNSET
    user_ids: list[UUID] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        include_assets = self.include_assets

        include_collections = self.include_collections

        permissions = self.permissions

        search_criteria = self.search_criteria.to_dict()

        group_ids: list[str] | None | Unset
        if isinstance(self.group_ids, Unset):
            group_ids = UNSET
        elif isinstance(self.group_ids, list):
            group_ids = []
            for group_ids_type_0_item_data in self.group_ids:
                group_ids_type_0_item = str(group_ids_type_0_item_data)
                group_ids.append(group_ids_type_0_item)

        else:
            group_ids = self.group_ids

        mode: None | str | Unset
        if isinstance(self.mode, Unset):
            mode = UNSET
        elif isinstance(self.mode, SearchCreateBulkACLsSchemaMode):
            mode = self.mode.value
        else:
            mode = self.mode

        user_ids: list[str] | None | Unset
        if isinstance(self.user_ids, Unset):
            user_ids = UNSET
        elif isinstance(self.user_ids, list):
            user_ids = []
            for user_ids_type_0_item_data in self.user_ids:
                user_ids_type_0_item = str(user_ids_type_0_item_data)
                user_ids.append(user_ids_type_0_item)

        else:
            user_ids = self.user_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "include_assets": include_assets,
                "include_collections": include_collections,
                "permissions": permissions,
                "search_criteria": search_criteria,
            }
        )
        if group_ids is not UNSET:
            field_dict["group_ids"] = group_ids
        if mode is not UNSET:
            field_dict["mode"] = mode
        if user_ids is not UNSET:
            field_dict["user_ids"] = user_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.search_create_bulk_ac_ls_schema_search_criteria import (
            SearchCreateBulkACLsSchemaSearchCriteria,
        )

        d = dict(src_dict)
        include_assets = d.pop("include_assets")

        include_collections = d.pop("include_collections")

        permissions = cast(list[str], d.pop("permissions"))

        search_criteria = SearchCreateBulkACLsSchemaSearchCriteria.from_dict(
            d.pop("search_criteria")
        )

        def _parse_group_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_ids_type_0 = []
                _group_ids_type_0 = data
                for group_ids_type_0_item_data in _group_ids_type_0:
                    group_ids_type_0_item = UUID(group_ids_type_0_item_data)

                    group_ids_type_0.append(group_ids_type_0_item)

                return group_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        group_ids = _parse_group_ids(d.pop("group_ids", UNSET))

        def _parse_mode(data: object) -> None | SearchCreateBulkACLsSchemaMode | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                mode_type_1 = SearchCreateBulkACLsSchemaMode(data)

                return mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SearchCreateBulkACLsSchemaMode | Unset, data)

        mode = _parse_mode(d.pop("mode", UNSET))

        def _parse_user_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                user_ids_type_0 = []
                _user_ids_type_0 = data
                for user_ids_type_0_item_data in _user_ids_type_0:
                    user_ids_type_0_item = UUID(user_ids_type_0_item_data)

                    user_ids_type_0.append(user_ids_type_0_item)

                return user_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        user_ids = _parse_user_ids(d.pop("user_ids", UNSET))

        search_create_bulk_ac_ls_schema = cls(
            include_assets=include_assets,
            include_collections=include_collections,
            permissions=permissions,
            search_criteria=search_criteria,
            group_ids=group_ids,
            mode=mode,
            user_ids=user_ids,
        )

        search_create_bulk_ac_ls_schema.additional_properties = d
        return search_create_bulk_ac_ls_schema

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

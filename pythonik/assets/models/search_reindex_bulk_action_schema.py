from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.search_reindex_bulk_action_schema_search_criteria import (
        SearchReindexBulkActionSchemaSearchCriteria,
    )


T = TypeVar("T", bound="SearchReindexBulkActionSchema")


@_attrs_define
class SearchReindexBulkActionSchema:
    """
    Attributes:
        search_criteria (SearchReindexBulkActionSchemaSearchCriteria):
        include_assets (bool | None | Unset):
        include_collections (bool | None | Unset):
        realms (list[str] | None | Unset):
        sync_to_another_dc (bool | None | Unset):
    """

    search_criteria: SearchReindexBulkActionSchemaSearchCriteria
    include_assets: bool | None | Unset = UNSET
    include_collections: bool | None | Unset = UNSET
    realms: list[str] | None | Unset = UNSET
    sync_to_another_dc: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        search_criteria = self.search_criteria.to_dict()

        include_assets: bool | None | Unset
        if isinstance(self.include_assets, Unset):
            include_assets = UNSET
        else:
            include_assets = self.include_assets

        include_collections: bool | None | Unset
        if isinstance(self.include_collections, Unset):
            include_collections = UNSET
        else:
            include_collections = self.include_collections

        realms: list[str] | None | Unset
        if isinstance(self.realms, Unset):
            realms = UNSET
        elif isinstance(self.realms, list):
            realms = self.realms

        else:
            realms = self.realms

        sync_to_another_dc: bool | None | Unset
        if isinstance(self.sync_to_another_dc, Unset):
            sync_to_another_dc = UNSET
        else:
            sync_to_another_dc = self.sync_to_another_dc

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "search_criteria": search_criteria,
            }
        )
        if include_assets is not UNSET:
            field_dict["include_assets"] = include_assets
        if include_collections is not UNSET:
            field_dict["include_collections"] = include_collections
        if realms is not UNSET:
            field_dict["realms"] = realms
        if sync_to_another_dc is not UNSET:
            field_dict["sync_to_another_dc"] = sync_to_another_dc

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.search_reindex_bulk_action_schema_search_criteria import (
            SearchReindexBulkActionSchemaSearchCriteria,
        )

        d = dict(src_dict)
        search_criteria = SearchReindexBulkActionSchemaSearchCriteria.from_dict(
            d.pop("search_criteria")
        )

        def _parse_include_assets(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        include_assets = _parse_include_assets(d.pop("include_assets", UNSET))

        def _parse_include_collections(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        include_collections = _parse_include_collections(
            d.pop("include_collections", UNSET)
        )

        def _parse_realms(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                realms_type_0 = cast(list[str], data)

                return realms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        realms = _parse_realms(d.pop("realms", UNSET))

        def _parse_sync_to_another_dc(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        sync_to_another_dc = _parse_sync_to_another_dc(
            d.pop("sync_to_another_dc", UNSET)
        )

        search_reindex_bulk_action_schema = cls(
            search_criteria=search_criteria,
            include_assets=include_assets,
            include_collections=include_collections,
            realms=realms,
            sync_to_another_dc=sync_to_another_dc,
        )

        search_reindex_bulk_action_schema.additional_properties = d
        return search_reindex_bulk_action_schema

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

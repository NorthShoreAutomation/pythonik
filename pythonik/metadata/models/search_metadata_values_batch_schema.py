from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.search_metadata_values_batch_schema_metadata_values import (
        SearchMetadataValuesBatchSchemaMetadataValues,
    )
    from ..models.search_metadata_values_batch_schema_search_criteria import (
        SearchMetadataValuesBatchSchemaSearchCriteria,
    )


T = TypeVar("T", bound="SearchMetadataValuesBatchSchema")


@_attrs_define
class SearchMetadataValuesBatchSchema:
    """
    Attributes:
        include_assets (bool):
        include_collections (bool):
        metadata_values (SearchMetadataValuesBatchSchemaMetadataValues):
        search_criteria (SearchMetadataValuesBatchSchemaSearchCriteria):
    """

    include_assets: bool
    include_collections: bool
    metadata_values: SearchMetadataValuesBatchSchemaMetadataValues
    search_criteria: SearchMetadataValuesBatchSchemaSearchCriteria
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        include_assets = self.include_assets

        include_collections = self.include_collections

        metadata_values = self.metadata_values.to_dict()

        search_criteria = self.search_criteria.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "include_assets": include_assets,
                "include_collections": include_collections,
                "metadata_values": metadata_values,
                "search_criteria": search_criteria,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.search_metadata_values_batch_schema_metadata_values import (
            SearchMetadataValuesBatchSchemaMetadataValues,
        )
        from ..models.search_metadata_values_batch_schema_search_criteria import (
            SearchMetadataValuesBatchSchemaSearchCriteria,
        )

        d = dict(src_dict)
        include_assets = d.pop("include_assets")

        include_collections = d.pop("include_collections")

        metadata_values = SearchMetadataValuesBatchSchemaMetadataValues.from_dict(
            d.pop("metadata_values")
        )

        search_criteria = SearchMetadataValuesBatchSchemaSearchCriteria.from_dict(
            d.pop("search_criteria")
        )

        search_metadata_values_batch_schema = cls(
            include_assets=include_assets,
            include_collections=include_collections,
            metadata_values=metadata_values,
            search_criteria=search_criteria,
        )

        search_metadata_values_batch_schema.additional_properties = d
        return search_metadata_values_batch_schema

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

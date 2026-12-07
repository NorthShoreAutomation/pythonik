from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.search_bulk_remove_approval_schema_search_criteria import (
        SearchBulkRemoveApprovalSchemaSearchCriteria,
    )


T = TypeVar("T", bound="SearchBulkRemoveApprovalSchema")


@_attrs_define
class SearchBulkRemoveApprovalSchema:
    """
    Attributes:
        search_criteria (SearchBulkRemoveApprovalSchemaSearchCriteria):
    """

    search_criteria: SearchBulkRemoveApprovalSchemaSearchCriteria
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        search_criteria = self.search_criteria.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "search_criteria": search_criteria,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.search_bulk_remove_approval_schema_search_criteria import (
            SearchBulkRemoveApprovalSchemaSearchCriteria,
        )

        d = dict(src_dict)
        search_criteria = SearchBulkRemoveApprovalSchemaSearchCriteria.from_dict(
            d.pop("search_criteria")
        )

        search_bulk_remove_approval_schema = cls(
            search_criteria=search_criteria,
        )

        search_bulk_remove_approval_schema.additional_properties = d
        return search_bulk_remove_approval_schema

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

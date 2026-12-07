from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cleanup_finding_ref_schema_kind import CleanupFindingRefSchemaKind

T = TypeVar("T", bound="CleanupFindingRefSchema")


@_attrs_define
class CleanupFindingRefSchema:
    """
    Attributes:
        id (UUID):
        kind (CleanupFindingRefSchemaKind):
        run_id (UUID):
    """

    id: UUID
    kind: CleanupFindingRefSchemaKind
    run_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        run_id = str(self.run_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "run_id": run_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = CleanupFindingRefSchemaKind(d.pop("kind"))

        run_id = UUID(d.pop("run_id"))

        cleanup_finding_ref_schema = cls(
            id=id,
            kind=kind,
            run_id=run_id,
        )

        cleanup_finding_ref_schema.additional_properties = d
        return cleanup_finding_ref_schema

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

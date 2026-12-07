from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BulkFaceStatusUpdateResultSchema")


@_attrs_define
class BulkFaceStatusUpdateResultSchema:
    """
    Attributes:
        skipped_face_ids (list[UUID] | None | Unset):
        updated_face_ids (list[UUID] | None | Unset):
    """

    skipped_face_ids: list[UUID] | None | Unset = UNSET
    updated_face_ids: list[UUID] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skipped_face_ids: list[str] | None | Unset
        if isinstance(self.skipped_face_ids, Unset):
            skipped_face_ids = UNSET
        elif isinstance(self.skipped_face_ids, list):
            skipped_face_ids = []
            for skipped_face_ids_type_0_item_data in self.skipped_face_ids:
                skipped_face_ids_type_0_item = str(skipped_face_ids_type_0_item_data)
                skipped_face_ids.append(skipped_face_ids_type_0_item)

        else:
            skipped_face_ids = self.skipped_face_ids

        updated_face_ids: list[str] | None | Unset
        if isinstance(self.updated_face_ids, Unset):
            updated_face_ids = UNSET
        elif isinstance(self.updated_face_ids, list):
            updated_face_ids = []
            for updated_face_ids_type_0_item_data in self.updated_face_ids:
                updated_face_ids_type_0_item = str(updated_face_ids_type_0_item_data)
                updated_face_ids.append(updated_face_ids_type_0_item)

        else:
            updated_face_ids = self.updated_face_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if skipped_face_ids is not UNSET:
            field_dict["skipped_face_ids"] = skipped_face_ids
        if updated_face_ids is not UNSET:
            field_dict["updated_face_ids"] = updated_face_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_skipped_face_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                skipped_face_ids_type_0 = []
                _skipped_face_ids_type_0 = data
                for skipped_face_ids_type_0_item_data in _skipped_face_ids_type_0:
                    skipped_face_ids_type_0_item = UUID(
                        skipped_face_ids_type_0_item_data
                    )

                    skipped_face_ids_type_0.append(skipped_face_ids_type_0_item)

                return skipped_face_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        skipped_face_ids = _parse_skipped_face_ids(d.pop("skipped_face_ids", UNSET))

        def _parse_updated_face_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                updated_face_ids_type_0 = []
                _updated_face_ids_type_0 = data
                for updated_face_ids_type_0_item_data in _updated_face_ids_type_0:
                    updated_face_ids_type_0_item = UUID(
                        updated_face_ids_type_0_item_data
                    )

                    updated_face_ids_type_0.append(updated_face_ids_type_0_item)

                return updated_face_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        updated_face_ids = _parse_updated_face_ids(d.pop("updated_face_ids", UNSET))

        bulk_face_status_update_result_schema = cls(
            skipped_face_ids=skipped_face_ids,
            updated_face_ids=updated_face_ids,
        )

        bulk_face_status_update_result_schema.additional_properties = d
        return bulk_face_status_update_result_schema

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.timeline_destination_expositions_type_0_item import (
    TimelineDestinationExpositionsType0Item,
)
from ..models.timeline_destination_on_existing import TimelineDestinationOnExisting
from ..types import UNSET, Unset

T = TypeVar("T", bound="TimelineDestination")


@_attrs_define
class TimelineDestination:
    """
    Attributes:
        editing_ui_host (None | str | Unset):
        expositions (list[TimelineDestinationExpositionsType0Item] | None | Unset):
        on_existing (None | TimelineDestinationOnExisting | Unset):
        storage_id (None | str | Unset):
    """

    editing_ui_host: None | str | Unset = UNSET
    expositions: list[TimelineDestinationExpositionsType0Item] | None | Unset = UNSET
    on_existing: None | TimelineDestinationOnExisting | Unset = UNSET
    storage_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        editing_ui_host: None | str | Unset
        if isinstance(self.editing_ui_host, Unset):
            editing_ui_host = UNSET
        else:
            editing_ui_host = self.editing_ui_host

        expositions: list[str] | None | Unset
        if isinstance(self.expositions, Unset):
            expositions = UNSET
        elif isinstance(self.expositions, list):
            expositions = []
            for expositions_type_0_item_data in self.expositions:
                expositions_type_0_item = expositions_type_0_item_data.value
                expositions.append(expositions_type_0_item)

        else:
            expositions = self.expositions

        on_existing: None | str | Unset
        if isinstance(self.on_existing, Unset):
            on_existing = UNSET
        elif isinstance(self.on_existing, TimelineDestinationOnExisting):
            on_existing = self.on_existing.value
        else:
            on_existing = self.on_existing

        storage_id: None | str | Unset
        if isinstance(self.storage_id, Unset):
            storage_id = UNSET
        else:
            storage_id = self.storage_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if editing_ui_host is not UNSET:
            field_dict["editing_ui_host"] = editing_ui_host
        if expositions is not UNSET:
            field_dict["expositions"] = expositions
        if on_existing is not UNSET:
            field_dict["on_existing"] = on_existing
        if storage_id is not UNSET:
            field_dict["storage_id"] = storage_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_editing_ui_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        editing_ui_host = _parse_editing_ui_host(d.pop("editing_ui_host", UNSET))

        def _parse_expositions(
            data: object,
        ) -> list[TimelineDestinationExpositionsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expositions_type_0 = []
                _expositions_type_0 = data
                for expositions_type_0_item_data in _expositions_type_0:
                    expositions_type_0_item = TimelineDestinationExpositionsType0Item(
                        expositions_type_0_item_data
                    )

                    expositions_type_0.append(expositions_type_0_item)

                return expositions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[TimelineDestinationExpositionsType0Item] | None | Unset, data
            )

        expositions = _parse_expositions(d.pop("expositions", UNSET))

        def _parse_on_existing(
            data: object,
        ) -> None | TimelineDestinationOnExisting | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                on_existing_type_1 = TimelineDestinationOnExisting(data)

                return on_existing_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TimelineDestinationOnExisting | Unset, data)

        on_existing = _parse_on_existing(d.pop("on_existing", UNSET))

        def _parse_storage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        storage_id = _parse_storage_id(d.pop("storage_id", UNSET))

        timeline_destination = cls(
            editing_ui_host=editing_ui_host,
            expositions=expositions,
            on_existing=on_existing,
            storage_id=storage_id,
        )

        timeline_destination.additional_properties = d
        return timeline_destination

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rights_allowed_actions_schema_allowed_actions_type_0_item import (
    RightsAllowedActionsSchemaAllowedActionsType0Item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RightsAllowedActionsSchema")


@_attrs_define
class RightsAllowedActionsSchema:
    """
    Attributes:
        allowed_actions (list[RightsAllowedActionsSchemaAllowedActionsType0Item] | None | Unset):
    """

    allowed_actions: (
        list[RightsAllowedActionsSchemaAllowedActionsType0Item] | None | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed_actions: list[str] | None | Unset
        if isinstance(self.allowed_actions, Unset):
            allowed_actions = UNSET
        elif isinstance(self.allowed_actions, list):
            allowed_actions = []
            for allowed_actions_type_0_item_data in self.allowed_actions:
                allowed_actions_type_0_item = allowed_actions_type_0_item_data.value
                allowed_actions.append(allowed_actions_type_0_item)

        else:
            allowed_actions = self.allowed_actions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allowed_actions is not UNSET:
            field_dict["allowed_actions"] = allowed_actions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_allowed_actions(
            data: object,
        ) -> list[RightsAllowedActionsSchemaAllowedActionsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_actions_type_0 = []
                _allowed_actions_type_0 = data
                for allowed_actions_type_0_item_data in _allowed_actions_type_0:
                    allowed_actions_type_0_item = (
                        RightsAllowedActionsSchemaAllowedActionsType0Item(
                            allowed_actions_type_0_item_data
                        )
                    )

                    allowed_actions_type_0.append(allowed_actions_type_0_item)

                return allowed_actions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[RightsAllowedActionsSchemaAllowedActionsType0Item] | None | Unset,
                data,
            )

        allowed_actions = _parse_allowed_actions(d.pop("allowed_actions", UNSET))

        rights_allowed_actions_schema = cls(
            allowed_actions=allowed_actions,
        )

        rights_allowed_actions_schema.additional_properties = d
        return rights_allowed_actions_schema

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AIConsentSignupSchema")


@_attrs_define
class AIConsentSignupSchema:
    """
    Attributes:
        accepted_by_email (None | str | Unset):
        accepted_by_user_id (None | Unset | UUID): The user who signed the terms, when there is one.
    """

    accepted_by_email: None | str | Unset = UNSET
    accepted_by_user_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accepted_by_email: None | str | Unset
        if isinstance(self.accepted_by_email, Unset):
            accepted_by_email = UNSET
        else:
            accepted_by_email = self.accepted_by_email

        accepted_by_user_id: None | str | Unset
        if isinstance(self.accepted_by_user_id, Unset):
            accepted_by_user_id = UNSET
        elif isinstance(self.accepted_by_user_id, UUID):
            accepted_by_user_id = str(self.accepted_by_user_id)
        else:
            accepted_by_user_id = self.accepted_by_user_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if accepted_by_email is not UNSET:
            field_dict["accepted_by_email"] = accepted_by_email
        if accepted_by_user_id is not UNSET:
            field_dict["accepted_by_user_id"] = accepted_by_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_accepted_by_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accepted_by_email = _parse_accepted_by_email(d.pop("accepted_by_email", UNSET))

        def _parse_accepted_by_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_by_user_id_type_0 = UUID(data)

                return accepted_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        accepted_by_user_id = _parse_accepted_by_user_id(
            d.pop("accepted_by_user_id", UNSET)
        )

        ai_consent_signup_schema = cls(
            accepted_by_email=accepted_by_email,
            accepted_by_user_id=accepted_by_user_id,
        )

        ai_consent_signup_schema.additional_properties = d
        return ai_consent_signup_schema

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

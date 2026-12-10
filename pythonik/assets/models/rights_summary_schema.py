from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rights_summary_schema_next_status import RightsSummarySchemaNextStatus
from ..models.rights_summary_schema_status import RightsSummarySchemaStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="RightsSummarySchema")


@_attrs_define
class RightsSummarySchema:
    """
    Attributes:
        date_next_change (datetime.datetime | None | Unset):
        next_status (None | RightsSummarySchemaNextStatus | Unset):
        status (None | RightsSummarySchemaStatus | Unset):
        usage_terms (list[str] | None | Unset):
    """

    date_next_change: datetime.datetime | None | Unset = UNSET
    next_status: None | RightsSummarySchemaNextStatus | Unset = UNSET
    status: None | RightsSummarySchemaStatus | Unset = UNSET
    usage_terms: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date_next_change: None | str | Unset
        if isinstance(self.date_next_change, Unset):
            date_next_change = UNSET
        elif isinstance(self.date_next_change, datetime.datetime):
            date_next_change = self.date_next_change.isoformat()
        else:
            date_next_change = self.date_next_change

        next_status: None | str | Unset
        if isinstance(self.next_status, Unset):
            next_status = UNSET
        elif isinstance(self.next_status, RightsSummarySchemaNextStatus):
            next_status = self.next_status.value
        else:
            next_status = self.next_status

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, RightsSummarySchemaStatus):
            status = self.status.value
        else:
            status = self.status

        usage_terms: list[str] | None | Unset
        if isinstance(self.usage_terms, Unset):
            usage_terms = UNSET
        elif isinstance(self.usage_terms, list):
            usage_terms = self.usage_terms

        else:
            usage_terms = self.usage_terms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if date_next_change is not UNSET:
            field_dict["date_next_change"] = date_next_change
        if next_status is not UNSET:
            field_dict["next_status"] = next_status
        if status is not UNSET:
            field_dict["status"] = status
        if usage_terms is not UNSET:
            field_dict["usage_terms"] = usage_terms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_date_next_change(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_next_change_type_0 = datetime.datetime.fromisoformat(data)

                return date_next_change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_next_change = _parse_date_next_change(d.pop("date_next_change", UNSET))

        def _parse_next_status(
            data: object,
        ) -> None | RightsSummarySchemaNextStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_status_type_1 = RightsSummarySchemaNextStatus(data)

                return next_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RightsSummarySchemaNextStatus | Unset, data)

        next_status = _parse_next_status(d.pop("next_status", UNSET))

        def _parse_status(data: object) -> None | RightsSummarySchemaStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = RightsSummarySchemaStatus(data)

                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RightsSummarySchemaStatus | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_usage_terms(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                usage_terms_type_0 = cast(list[str], data)

                return usage_terms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        usage_terms = _parse_usage_terms(d.pop("usage_terms", UNSET))

        rights_summary_schema = cls(
            date_next_change=date_next_change,
            next_status=next_status,
            status=status,
            usage_terms=usage_terms,
        )

        rights_summary_schema.additional_properties = d
        return rights_summary_schema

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

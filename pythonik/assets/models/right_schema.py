from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.right_schema_after_end_status import RightSchemaAfterEndStatus
from ..models.right_schema_status import RightSchemaStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rights_usage_term_ref import RightsUsageTermRef


T = TypeVar("T", bound="RightSchema")


@_attrs_define
class RightSchema:
    """
    Attributes:
        after_end_status (None | RightSchemaAfterEndStatus | Unset):
        date_created (datetime.datetime | None | Unset):
        date_end (datetime.datetime | None | Unset):
        date_modified (datetime.datetime | None | Unset):
        date_start (datetime.datetime | None | Unset):
        date_status_set (datetime.datetime | None | Unset):
        has_multiple_assignments (bool | None | Unset):
        id (None | Unset | UUID):
        is_standalone (bool | None | Unset):
        record_type (None | str | Unset):
        status (None | RightSchemaStatus | Unset):
        status_reason (None | str | Unset):
        status_set_by (None | Unset | UUID):
        usage_term (None | RightsUsageTermRef | Unset):
        usage_term_id (None | Unset | UUID):
    """

    after_end_status: None | RightSchemaAfterEndStatus | Unset = UNSET
    date_created: datetime.datetime | None | Unset = UNSET
    date_end: datetime.datetime | None | Unset = UNSET
    date_modified: datetime.datetime | None | Unset = UNSET
    date_start: datetime.datetime | None | Unset = UNSET
    date_status_set: datetime.datetime | None | Unset = UNSET
    has_multiple_assignments: bool | None | Unset = UNSET
    id: None | Unset | UUID = UNSET
    is_standalone: bool | None | Unset = UNSET
    record_type: None | str | Unset = UNSET
    status: None | RightSchemaStatus | Unset = UNSET
    status_reason: None | str | Unset = UNSET
    status_set_by: None | Unset | UUID = UNSET
    usage_term: None | RightsUsageTermRef | Unset = UNSET
    usage_term_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.rights_usage_term_ref import RightsUsageTermRef

        after_end_status: None | str | Unset
        if isinstance(self.after_end_status, Unset):
            after_end_status = UNSET
        elif isinstance(self.after_end_status, RightSchemaAfterEndStatus):
            after_end_status = self.after_end_status.value
        else:
            after_end_status = self.after_end_status

        date_created: None | str | Unset
        if isinstance(self.date_created, Unset):
            date_created = UNSET
        elif isinstance(self.date_created, datetime.datetime):
            date_created = self.date_created.isoformat()
        else:
            date_created = self.date_created

        date_end: None | str | Unset
        if isinstance(self.date_end, Unset):
            date_end = UNSET
        elif isinstance(self.date_end, datetime.datetime):
            date_end = self.date_end.isoformat()
        else:
            date_end = self.date_end

        date_modified: None | str | Unset
        if isinstance(self.date_modified, Unset):
            date_modified = UNSET
        elif isinstance(self.date_modified, datetime.datetime):
            date_modified = self.date_modified.isoformat()
        else:
            date_modified = self.date_modified

        date_start: None | str | Unset
        if isinstance(self.date_start, Unset):
            date_start = UNSET
        elif isinstance(self.date_start, datetime.datetime):
            date_start = self.date_start.isoformat()
        else:
            date_start = self.date_start

        date_status_set: None | str | Unset
        if isinstance(self.date_status_set, Unset):
            date_status_set = UNSET
        elif isinstance(self.date_status_set, datetime.datetime):
            date_status_set = self.date_status_set.isoformat()
        else:
            date_status_set = self.date_status_set

        has_multiple_assignments: bool | None | Unset
        if isinstance(self.has_multiple_assignments, Unset):
            has_multiple_assignments = UNSET
        else:
            has_multiple_assignments = self.has_multiple_assignments

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        is_standalone: bool | None | Unset
        if isinstance(self.is_standalone, Unset):
            is_standalone = UNSET
        else:
            is_standalone = self.is_standalone

        record_type: None | str | Unset
        if isinstance(self.record_type, Unset):
            record_type = UNSET
        else:
            record_type = self.record_type

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, RightSchemaStatus):
            status = self.status.value
        else:
            status = self.status

        status_reason: None | str | Unset
        if isinstance(self.status_reason, Unset):
            status_reason = UNSET
        else:
            status_reason = self.status_reason

        status_set_by: None | str | Unset
        if isinstance(self.status_set_by, Unset):
            status_set_by = UNSET
        elif isinstance(self.status_set_by, UUID):
            status_set_by = str(self.status_set_by)
        else:
            status_set_by = self.status_set_by

        usage_term: dict[str, Any] | None | Unset
        if isinstance(self.usage_term, Unset):
            usage_term = UNSET
        elif isinstance(self.usage_term, RightsUsageTermRef):
            usage_term = self.usage_term.to_dict()
        else:
            usage_term = self.usage_term

        usage_term_id: None | str | Unset
        if isinstance(self.usage_term_id, Unset):
            usage_term_id = UNSET
        elif isinstance(self.usage_term_id, UUID):
            usage_term_id = str(self.usage_term_id)
        else:
            usage_term_id = self.usage_term_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if after_end_status is not UNSET:
            field_dict["after_end_status"] = after_end_status
        if date_created is not UNSET:
            field_dict["date_created"] = date_created
        if date_end is not UNSET:
            field_dict["date_end"] = date_end
        if date_modified is not UNSET:
            field_dict["date_modified"] = date_modified
        if date_start is not UNSET:
            field_dict["date_start"] = date_start
        if date_status_set is not UNSET:
            field_dict["date_status_set"] = date_status_set
        if has_multiple_assignments is not UNSET:
            field_dict["has_multiple_assignments"] = has_multiple_assignments
        if id is not UNSET:
            field_dict["id"] = id
        if is_standalone is not UNSET:
            field_dict["is_standalone"] = is_standalone
        if record_type is not UNSET:
            field_dict["record_type"] = record_type
        if status is not UNSET:
            field_dict["status"] = status
        if status_reason is not UNSET:
            field_dict["status_reason"] = status_reason
        if status_set_by is not UNSET:
            field_dict["status_set_by"] = status_set_by
        if usage_term is not UNSET:
            field_dict["usage_term"] = usage_term
        if usage_term_id is not UNSET:
            field_dict["usage_term_id"] = usage_term_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rights_usage_term_ref import RightsUsageTermRef

        d = dict(src_dict)

        def _parse_after_end_status(
            data: object,
        ) -> None | RightSchemaAfterEndStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                after_end_status_type_1 = RightSchemaAfterEndStatus(data)

                return after_end_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RightSchemaAfterEndStatus | Unset, data)

        after_end_status = _parse_after_end_status(d.pop("after_end_status", UNSET))

        def _parse_date_created(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_created_type_0 = datetime.datetime.fromisoformat(data)

                return date_created_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_created = _parse_date_created(d.pop("date_created", UNSET))

        def _parse_date_end(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_end_type_0 = datetime.datetime.fromisoformat(data)

                return date_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_end = _parse_date_end(d.pop("date_end", UNSET))

        def _parse_date_modified(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_modified_type_0 = datetime.datetime.fromisoformat(data)

                return date_modified_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_modified = _parse_date_modified(d.pop("date_modified", UNSET))

        def _parse_date_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_start_type_0 = datetime.datetime.fromisoformat(data)

                return date_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_start = _parse_date_start(d.pop("date_start", UNSET))

        def _parse_date_status_set(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_status_set_type_0 = datetime.datetime.fromisoformat(data)

                return date_status_set_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_status_set = _parse_date_status_set(d.pop("date_status_set", UNSET))

        def _parse_has_multiple_assignments(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_multiple_assignments = _parse_has_multiple_assignments(
            d.pop("has_multiple_assignments", UNSET)
        )

        def _parse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)

                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_is_standalone(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_standalone = _parse_is_standalone(d.pop("is_standalone", UNSET))

        def _parse_record_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        record_type = _parse_record_type(d.pop("record_type", UNSET))

        def _parse_status(data: object) -> None | RightSchemaStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = RightSchemaStatus(data)

                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RightSchemaStatus | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_status_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_reason = _parse_status_reason(d.pop("status_reason", UNSET))

        def _parse_status_set_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_set_by_type_0 = UUID(data)

                return status_set_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        status_set_by = _parse_status_set_by(d.pop("status_set_by", UNSET))

        def _parse_usage_term(data: object) -> None | RightsUsageTermRef | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                usage_term_type_1 = RightsUsageTermRef.from_dict(data)

                return usage_term_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RightsUsageTermRef | Unset, data)

        usage_term = _parse_usage_term(d.pop("usage_term", UNSET))

        def _parse_usage_term_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                usage_term_id_type_0 = UUID(data)

                return usage_term_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        usage_term_id = _parse_usage_term_id(d.pop("usage_term_id", UNSET))

        right_schema = cls(
            after_end_status=after_end_status,
            date_created=date_created,
            date_end=date_end,
            date_modified=date_modified,
            date_start=date_start,
            date_status_set=date_status_set,
            has_multiple_assignments=has_multiple_assignments,
            id=id,
            is_standalone=is_standalone,
            record_type=record_type,
            status=status,
            status_reason=status_reason,
            status_set_by=status_set_by,
            usage_term=usage_term,
            usage_term_id=usage_term_id,
        )

        right_schema.additional_properties = d
        return right_schema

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

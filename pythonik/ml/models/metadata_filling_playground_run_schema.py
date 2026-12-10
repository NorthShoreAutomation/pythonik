from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.metadata_filling_playground_run_schema_status import (
    MetadataFillingPlaygroundRunSchemaStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metadata_filling_playground_run_schema_selected_context_parts_type_0 import (
        MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0,
    )
    from ..models.metadata_filling_playground_run_schema_unknown_reasons_type_0 import (
        MetadataFillingPlaygroundRunSchemaUnknownReasonsType0,
    )


T = TypeVar("T", bound="MetadataFillingPlaygroundRunSchema")


@_attrs_define
class MetadataFillingPlaygroundRunSchema:
    """
    Attributes:
        asset_id (None | Unset | UUID):
        date_created (datetime.datetime | None | Unset):
        date_finished (datetime.datetime | None | Unset):
        date_started (datetime.datetime | None | Unset):
        errors (list[str] | None | Unset):
        field_names (list[str] | None | Unset):
        field_values (Any | Unset): Proposal shape: {field: {field_values: [{value, ai_generated}]}}
        fields_remaining (int | None | Unset):
        llm_responded (bool | None | Unset):
        run_id (None | Unset | UUID):
        selected_context_parts (MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0 | None | Unset):
        skipped_fields (list[str] | None | Unset):
        status (MetadataFillingPlaygroundRunSchemaStatus | None | Unset):
        unknown_reasons (MetadataFillingPlaygroundRunSchemaUnknownReasonsType0 | None | Unset):
        version_id (None | Unset | UUID):
        view_id (None | Unset | UUID):
        warnings (list[str] | None | Unset):
    """

    asset_id: None | Unset | UUID = UNSET
    date_created: datetime.datetime | None | Unset = UNSET
    date_finished: datetime.datetime | None | Unset = UNSET
    date_started: datetime.datetime | None | Unset = UNSET
    errors: list[str] | None | Unset = UNSET
    field_names: list[str] | None | Unset = UNSET
    field_values: Any | Unset = UNSET
    fields_remaining: int | None | Unset = UNSET
    llm_responded: bool | None | Unset = UNSET
    run_id: None | Unset | UUID = UNSET
    selected_context_parts: (
        MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0 | None | Unset
    ) = UNSET
    skipped_fields: list[str] | None | Unset = UNSET
    status: MetadataFillingPlaygroundRunSchemaStatus | None | Unset = UNSET
    unknown_reasons: (
        MetadataFillingPlaygroundRunSchemaUnknownReasonsType0 | None | Unset
    ) = UNSET
    version_id: None | Unset | UUID = UNSET
    view_id: None | Unset | UUID = UNSET
    warnings: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata_filling_playground_run_schema_selected_context_parts_type_0 import (
            MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0,
        )
        from ..models.metadata_filling_playground_run_schema_unknown_reasons_type_0 import (
            MetadataFillingPlaygroundRunSchemaUnknownReasonsType0,
        )

        asset_id: None | str | Unset
        if isinstance(self.asset_id, Unset):
            asset_id = UNSET
        elif isinstance(self.asset_id, UUID):
            asset_id = str(self.asset_id)
        else:
            asset_id = self.asset_id

        date_created: None | str | Unset
        if isinstance(self.date_created, Unset):
            date_created = UNSET
        elif isinstance(self.date_created, datetime.datetime):
            date_created = self.date_created.isoformat()
        else:
            date_created = self.date_created

        date_finished: None | str | Unset
        if isinstance(self.date_finished, Unset):
            date_finished = UNSET
        elif isinstance(self.date_finished, datetime.datetime):
            date_finished = self.date_finished.isoformat()
        else:
            date_finished = self.date_finished

        date_started: None | str | Unset
        if isinstance(self.date_started, Unset):
            date_started = UNSET
        elif isinstance(self.date_started, datetime.datetime):
            date_started = self.date_started.isoformat()
        else:
            date_started = self.date_started

        errors: list[str] | None | Unset
        if isinstance(self.errors, Unset):
            errors = UNSET
        elif isinstance(self.errors, list):
            errors = self.errors

        else:
            errors = self.errors

        field_names: list[str] | None | Unset
        if isinstance(self.field_names, Unset):
            field_names = UNSET
        elif isinstance(self.field_names, list):
            field_names = self.field_names

        else:
            field_names = self.field_names

        field_values = self.field_values

        fields_remaining: int | None | Unset
        if isinstance(self.fields_remaining, Unset):
            fields_remaining = UNSET
        else:
            fields_remaining = self.fields_remaining

        llm_responded: bool | None | Unset
        if isinstance(self.llm_responded, Unset):
            llm_responded = UNSET
        else:
            llm_responded = self.llm_responded

        run_id: None | str | Unset
        if isinstance(self.run_id, Unset):
            run_id = UNSET
        elif isinstance(self.run_id, UUID):
            run_id = str(self.run_id)
        else:
            run_id = self.run_id

        selected_context_parts: dict[str, Any] | None | Unset
        if isinstance(self.selected_context_parts, Unset):
            selected_context_parts = UNSET
        elif isinstance(
            self.selected_context_parts,
            MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0,
        ):
            selected_context_parts = self.selected_context_parts.to_dict()
        else:
            selected_context_parts = self.selected_context_parts

        skipped_fields: list[str] | None | Unset
        if isinstance(self.skipped_fields, Unset):
            skipped_fields = UNSET
        elif isinstance(self.skipped_fields, list):
            skipped_fields = self.skipped_fields

        else:
            skipped_fields = self.skipped_fields

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, MetadataFillingPlaygroundRunSchemaStatus):
            status = self.status.value
        else:
            status = self.status

        unknown_reasons: dict[str, Any] | None | Unset
        if isinstance(self.unknown_reasons, Unset):
            unknown_reasons = UNSET
        elif isinstance(
            self.unknown_reasons, MetadataFillingPlaygroundRunSchemaUnknownReasonsType0
        ):
            unknown_reasons = self.unknown_reasons.to_dict()
        else:
            unknown_reasons = self.unknown_reasons

        version_id: None | str | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        elif isinstance(self.version_id, UUID):
            version_id = str(self.version_id)
        else:
            version_id = self.version_id

        view_id: None | str | Unset
        if isinstance(self.view_id, Unset):
            view_id = UNSET
        elif isinstance(self.view_id, UUID):
            view_id = str(self.view_id)
        else:
            view_id = self.view_id

        warnings: list[str] | None | Unset
        if isinstance(self.warnings, Unset):
            warnings = UNSET
        elif isinstance(self.warnings, list):
            warnings = self.warnings

        else:
            warnings = self.warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if asset_id is not UNSET:
            field_dict["asset_id"] = asset_id
        if date_created is not UNSET:
            field_dict["date_created"] = date_created
        if date_finished is not UNSET:
            field_dict["date_finished"] = date_finished
        if date_started is not UNSET:
            field_dict["date_started"] = date_started
        if errors is not UNSET:
            field_dict["errors"] = errors
        if field_names is not UNSET:
            field_dict["field_names"] = field_names
        if field_values is not UNSET:
            field_dict["field_values"] = field_values
        if fields_remaining is not UNSET:
            field_dict["fields_remaining"] = fields_remaining
        if llm_responded is not UNSET:
            field_dict["llm_responded"] = llm_responded
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if selected_context_parts is not UNSET:
            field_dict["selected_context_parts"] = selected_context_parts
        if skipped_fields is not UNSET:
            field_dict["skipped_fields"] = skipped_fields
        if status is not UNSET:
            field_dict["status"] = status
        if unknown_reasons is not UNSET:
            field_dict["unknown_reasons"] = unknown_reasons
        if version_id is not UNSET:
            field_dict["version_id"] = version_id
        if view_id is not UNSET:
            field_dict["view_id"] = view_id
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata_filling_playground_run_schema_selected_context_parts_type_0 import (
            MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0,
        )
        from ..models.metadata_filling_playground_run_schema_unknown_reasons_type_0 import (
            MetadataFillingPlaygroundRunSchemaUnknownReasonsType0,
        )

        d = dict(src_dict)

        def _parse_asset_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                asset_id_type_0 = UUID(data)

                return asset_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        asset_id = _parse_asset_id(d.pop("asset_id", UNSET))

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

        def _parse_date_finished(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_finished_type_0 = datetime.datetime.fromisoformat(data)

                return date_finished_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_finished = _parse_date_finished(d.pop("date_finished", UNSET))

        def _parse_date_started(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_started_type_0 = datetime.datetime.fromisoformat(data)

                return date_started_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_started = _parse_date_started(d.pop("date_started", UNSET))

        def _parse_errors(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                errors_type_0 = cast(list[str], data)

                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        errors = _parse_errors(d.pop("errors", UNSET))

        def _parse_field_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                field_names_type_0 = cast(list[str], data)

                return field_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        field_names = _parse_field_names(d.pop("field_names", UNSET))

        field_values = d.pop("field_values", UNSET)

        def _parse_fields_remaining(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fields_remaining = _parse_fields_remaining(d.pop("fields_remaining", UNSET))

        def _parse_llm_responded(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        llm_responded = _parse_llm_responded(d.pop("llm_responded", UNSET))

        def _parse_run_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                run_id_type_0 = UUID(data)

                return run_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        run_id = _parse_run_id(d.pop("run_id", UNSET))

        def _parse_selected_context_parts(
            data: object,
        ) -> MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                selected_context_parts_type_0 = MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0.from_dict(
                    data
                )

                return selected_context_parts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                MetadataFillingPlaygroundRunSchemaSelectedContextPartsType0
                | None
                | Unset,
                data,
            )

        selected_context_parts = _parse_selected_context_parts(
            d.pop("selected_context_parts", UNSET)
        )

        def _parse_skipped_fields(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                skipped_fields_type_0 = cast(list[str], data)

                return skipped_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        skipped_fields = _parse_skipped_fields(d.pop("skipped_fields", UNSET))

        def _parse_status(
            data: object,
        ) -> MetadataFillingPlaygroundRunSchemaStatus | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = MetadataFillingPlaygroundRunSchemaStatus(data)

                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MetadataFillingPlaygroundRunSchemaStatus | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_unknown_reasons(
            data: object,
        ) -> MetadataFillingPlaygroundRunSchemaUnknownReasonsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unknown_reasons_type_0 = (
                    MetadataFillingPlaygroundRunSchemaUnknownReasonsType0.from_dict(
                        data
                    )
                )

                return unknown_reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                MetadataFillingPlaygroundRunSchemaUnknownReasonsType0 | None | Unset,
                data,
            )

        unknown_reasons = _parse_unknown_reasons(d.pop("unknown_reasons", UNSET))

        def _parse_version_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                version_id_type_0 = UUID(data)

                return version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        version_id = _parse_version_id(d.pop("version_id", UNSET))

        def _parse_view_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                view_id_type_0 = UUID(data)

                return view_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        view_id = _parse_view_id(d.pop("view_id", UNSET))

        def _parse_warnings(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = cast(list[str], data)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        warnings = _parse_warnings(d.pop("warnings", UNSET))

        metadata_filling_playground_run_schema = cls(
            asset_id=asset_id,
            date_created=date_created,
            date_finished=date_finished,
            date_started=date_started,
            errors=errors,
            field_names=field_names,
            field_values=field_values,
            fields_remaining=fields_remaining,
            llm_responded=llm_responded,
            run_id=run_id,
            selected_context_parts=selected_context_parts,
            skipped_fields=skipped_fields,
            status=status,
            unknown_reasons=unknown_reasons,
            version_id=version_id,
            view_id=view_id,
            warnings=warnings,
        )

        metadata_filling_playground_run_schema.additional_properties = d
        return metadata_filling_playground_run_schema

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

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cleanup_run_schema_counts_type_0 import CleanupRunSchemaCountsType0
    from ..models.cleanup_run_schema_metrics_type_0 import CleanupRunSchemaMetricsType0


T = TypeVar("T", bound="CleanupRunSchema")


@_attrs_define
class CleanupRunSchema:
    """
    Attributes:
        counts (CleanupRunSchemaCountsType0 | None | Unset):
        faces_scanned (int | None | Unset):
        finished_at (datetime.datetime | None | Unset):
        job_id (None | Unset | UUID):
        metrics (CleanupRunSchemaMetricsType0 | None | Unset):
        mode (None | str | Unset):
        persons_scanned (int | None | Unset):
        run_id (None | Unset | UUID):
        started_at (datetime.datetime | None | Unset):
        status (None | str | Unset):
        sweep_id (None | Unset | UUID):
        trigger (None | str | Unset):
    """

    counts: CleanupRunSchemaCountsType0 | None | Unset = UNSET
    faces_scanned: int | None | Unset = UNSET
    finished_at: datetime.datetime | None | Unset = UNSET
    job_id: None | Unset | UUID = UNSET
    metrics: CleanupRunSchemaMetricsType0 | None | Unset = UNSET
    mode: None | str | Unset = UNSET
    persons_scanned: int | None | Unset = UNSET
    run_id: None | Unset | UUID = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    status: None | str | Unset = UNSET
    sweep_id: None | Unset | UUID = UNSET
    trigger: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.cleanup_run_schema_counts_type_0 import (
            CleanupRunSchemaCountsType0,
        )
        from ..models.cleanup_run_schema_metrics_type_0 import (
            CleanupRunSchemaMetricsType0,
        )

        counts: dict[str, Any] | None | Unset
        if isinstance(self.counts, Unset):
            counts = UNSET
        elif isinstance(self.counts, CleanupRunSchemaCountsType0):
            counts = self.counts.to_dict()
        else:
            counts = self.counts

        faces_scanned: int | None | Unset
        if isinstance(self.faces_scanned, Unset):
            faces_scanned = UNSET
        else:
            faces_scanned = self.faces_scanned

        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        elif isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        elif isinstance(self.job_id, UUID):
            job_id = str(self.job_id)
        else:
            job_id = self.job_id

        metrics: dict[str, Any] | None | Unset
        if isinstance(self.metrics, Unset):
            metrics = UNSET
        elif isinstance(self.metrics, CleanupRunSchemaMetricsType0):
            metrics = self.metrics.to_dict()
        else:
            metrics = self.metrics

        mode: None | str | Unset
        if isinstance(self.mode, Unset):
            mode = UNSET
        else:
            mode = self.mode

        persons_scanned: int | None | Unset
        if isinstance(self.persons_scanned, Unset):
            persons_scanned = UNSET
        else:
            persons_scanned = self.persons_scanned

        run_id: None | str | Unset
        if isinstance(self.run_id, Unset):
            run_id = UNSET
        elif isinstance(self.run_id, UUID):
            run_id = str(self.run_id)
        else:
            run_id = self.run_id

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        sweep_id: None | str | Unset
        if isinstance(self.sweep_id, Unset):
            sweep_id = UNSET
        elif isinstance(self.sweep_id, UUID):
            sweep_id = str(self.sweep_id)
        else:
            sweep_id = self.sweep_id

        trigger: None | str | Unset
        if isinstance(self.trigger, Unset):
            trigger = UNSET
        else:
            trigger = self.trigger

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if counts is not UNSET:
            field_dict["counts"] = counts
        if faces_scanned is not UNSET:
            field_dict["faces_scanned"] = faces_scanned
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if job_id is not UNSET:
            field_dict["job_id"] = job_id
        if metrics is not UNSET:
            field_dict["metrics"] = metrics
        if mode is not UNSET:
            field_dict["mode"] = mode
        if persons_scanned is not UNSET:
            field_dict["persons_scanned"] = persons_scanned
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if status is not UNSET:
            field_dict["status"] = status
        if sweep_id is not UNSET:
            field_dict["sweep_id"] = sweep_id
        if trigger is not UNSET:
            field_dict["trigger"] = trigger

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cleanup_run_schema_counts_type_0 import (
            CleanupRunSchemaCountsType0,
        )
        from ..models.cleanup_run_schema_metrics_type_0 import (
            CleanupRunSchemaMetricsType0,
        )

        d = dict(src_dict)

        def _parse_counts(data: object) -> CleanupRunSchemaCountsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                counts_type_0 = CleanupRunSchemaCountsType0.from_dict(data)

                return counts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CleanupRunSchemaCountsType0 | None | Unset, data)

        counts = _parse_counts(d.pop("counts", UNSET))

        def _parse_faces_scanned(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        faces_scanned = _parse_faces_scanned(d.pop("faces_scanned", UNSET))

        def _parse_finished_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)

                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        finished_at = _parse_finished_at(d.pop("finished_at", UNSET))

        def _parse_job_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                job_id_type_0 = UUID(data)

                return job_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        job_id = _parse_job_id(d.pop("job_id", UNSET))

        def _parse_metrics(data: object) -> CleanupRunSchemaMetricsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metrics_type_0 = CleanupRunSchemaMetricsType0.from_dict(data)

                return metrics_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CleanupRunSchemaMetricsType0 | None | Unset, data)

        metrics = _parse_metrics(d.pop("metrics", UNSET))

        def _parse_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mode = _parse_mode(d.pop("mode", UNSET))

        def _parse_persons_scanned(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        persons_scanned = _parse_persons_scanned(d.pop("persons_scanned", UNSET))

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

        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("started_at", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_sweep_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sweep_id_type_0 = UUID(data)

                return sweep_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        sweep_id = _parse_sweep_id(d.pop("sweep_id", UNSET))

        def _parse_trigger(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trigger = _parse_trigger(d.pop("trigger", UNSET))

        cleanup_run_schema = cls(
            counts=counts,
            faces_scanned=faces_scanned,
            finished_at=finished_at,
            job_id=job_id,
            metrics=metrics,
            mode=mode,
            persons_scanned=persons_scanned,
            run_id=run_id,
            started_at=started_at,
            status=status,
            sweep_id=sweep_id,
            trigger=trigger,
        )

        cleanup_run_schema.additional_properties = d
        return cleanup_run_schema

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

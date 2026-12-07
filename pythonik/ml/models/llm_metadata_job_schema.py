from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LLMMetadataJobSchema")


@_attrs_define
class LLMMetadataJobSchema:
    """
    Attributes:
        field_names (list[str]):
        view_id (UUID):
        asset_id (None | str | Unset):
        auto_accept (bool | None | Unset):  Default: False.
        automation_id (None | str | Unset):
        force_transcoder (None | str | Unset):
        group_ids (list[str] | None | Unset):
        is_admin (bool | None | Unset):  Default: False.
        overwrite (bool | None | Unset):  Default: True.
        parent_job_id (None | str | Unset):
        requested_at (float | None | Unset):
        version_id (None | str | Unset):
    """

    field_names: list[str]
    view_id: UUID
    asset_id: None | str | Unset = UNSET
    auto_accept: bool | None | Unset = False
    automation_id: None | str | Unset = UNSET
    force_transcoder: None | str | Unset = UNSET
    group_ids: list[str] | None | Unset = UNSET
    is_admin: bool | None | Unset = False
    overwrite: bool | None | Unset = True
    parent_job_id: None | str | Unset = UNSET
    requested_at: float | None | Unset = UNSET
    version_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_names = self.field_names

        view_id = str(self.view_id)

        asset_id: None | str | Unset
        if isinstance(self.asset_id, Unset):
            asset_id = UNSET
        else:
            asset_id = self.asset_id

        auto_accept: bool | None | Unset
        if isinstance(self.auto_accept, Unset):
            auto_accept = UNSET
        else:
            auto_accept = self.auto_accept

        automation_id: None | str | Unset
        if isinstance(self.automation_id, Unset):
            automation_id = UNSET
        else:
            automation_id = self.automation_id

        force_transcoder: None | str | Unset
        if isinstance(self.force_transcoder, Unset):
            force_transcoder = UNSET
        else:
            force_transcoder = self.force_transcoder

        group_ids: list[str] | None | Unset
        if isinstance(self.group_ids, Unset):
            group_ids = UNSET
        elif isinstance(self.group_ids, list):
            group_ids = self.group_ids

        else:
            group_ids = self.group_ids

        is_admin: bool | None | Unset
        if isinstance(self.is_admin, Unset):
            is_admin = UNSET
        else:
            is_admin = self.is_admin

        overwrite: bool | None | Unset
        if isinstance(self.overwrite, Unset):
            overwrite = UNSET
        else:
            overwrite = self.overwrite

        parent_job_id: None | str | Unset
        if isinstance(self.parent_job_id, Unset):
            parent_job_id = UNSET
        else:
            parent_job_id = self.parent_job_id

        requested_at: float | None | Unset
        if isinstance(self.requested_at, Unset):
            requested_at = UNSET
        else:
            requested_at = self.requested_at

        version_id: None | str | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        else:
            version_id = self.version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field_names": field_names,
                "view_id": view_id,
            }
        )
        if asset_id is not UNSET:
            field_dict["asset_id"] = asset_id
        if auto_accept is not UNSET:
            field_dict["auto_accept"] = auto_accept
        if automation_id is not UNSET:
            field_dict["automation_id"] = automation_id
        if force_transcoder is not UNSET:
            field_dict["force_transcoder"] = force_transcoder
        if group_ids is not UNSET:
            field_dict["group_ids"] = group_ids
        if is_admin is not UNSET:
            field_dict["is_admin"] = is_admin
        if overwrite is not UNSET:
            field_dict["overwrite"] = overwrite
        if parent_job_id is not UNSET:
            field_dict["parent_job_id"] = parent_job_id
        if requested_at is not UNSET:
            field_dict["requested_at"] = requested_at
        if version_id is not UNSET:
            field_dict["version_id"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_names = cast(list[str], d.pop("field_names"))

        view_id = UUID(d.pop("view_id"))

        def _parse_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_id = _parse_asset_id(d.pop("asset_id", UNSET))

        def _parse_auto_accept(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auto_accept = _parse_auto_accept(d.pop("auto_accept", UNSET))

        def _parse_automation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        automation_id = _parse_automation_id(d.pop("automation_id", UNSET))

        def _parse_force_transcoder(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        force_transcoder = _parse_force_transcoder(d.pop("force_transcoder", UNSET))

        def _parse_group_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_ids_type_0 = cast(list[str], data)

                return group_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        group_ids = _parse_group_ids(d.pop("group_ids", UNSET))

        def _parse_is_admin(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_admin = _parse_is_admin(d.pop("is_admin", UNSET))

        def _parse_overwrite(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        overwrite = _parse_overwrite(d.pop("overwrite", UNSET))

        def _parse_parent_job_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_job_id = _parse_parent_job_id(d.pop("parent_job_id", UNSET))

        def _parse_requested_at(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        requested_at = _parse_requested_at(d.pop("requested_at", UNSET))

        def _parse_version_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_id = _parse_version_id(d.pop("version_id", UNSET))

        llm_metadata_job_schema = cls(
            field_names=field_names,
            view_id=view_id,
            asset_id=asset_id,
            auto_accept=auto_accept,
            automation_id=automation_id,
            force_transcoder=force_transcoder,
            group_ids=group_ids,
            is_admin=is_admin,
            overwrite=overwrite,
            parent_job_id=parent_job_id,
            requested_at=requested_at,
            version_id=version_id,
        )

        llm_metadata_job_schema.additional_properties = d
        return llm_metadata_job_schema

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

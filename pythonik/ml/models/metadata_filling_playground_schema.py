from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metadata_filling_playground_schema_prompt_overrides_type_0 import (
        MetadataFillingPlaygroundSchemaPromptOverridesType0,
    )


T = TypeVar("T", bound="MetadataFillingPlaygroundSchema")


@_attrs_define
class MetadataFillingPlaygroundSchema:
    """
    Attributes:
        field_names (list[str] | None | Unset): Subset of the view's AI-eligible fields; all of them when omitted
        prompt_overrides (MetadataFillingPlaygroundSchemaPromptOverridesType0 | None | Unset): Field name to
            ai_prompt_description, used for this run only
        version_id (None | Unset | UUID):
    """

    field_names: list[str] | None | Unset = UNSET
    prompt_overrides: (
        MetadataFillingPlaygroundSchemaPromptOverridesType0 | None | Unset
    ) = UNSET
    version_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata_filling_playground_schema_prompt_overrides_type_0 import (
            MetadataFillingPlaygroundSchemaPromptOverridesType0,
        )

        field_names: list[str] | None | Unset
        if isinstance(self.field_names, Unset):
            field_names = UNSET
        elif isinstance(self.field_names, list):
            field_names = self.field_names

        else:
            field_names = self.field_names

        prompt_overrides: dict[str, Any] | None | Unset
        if isinstance(self.prompt_overrides, Unset):
            prompt_overrides = UNSET
        elif isinstance(
            self.prompt_overrides, MetadataFillingPlaygroundSchemaPromptOverridesType0
        ):
            prompt_overrides = self.prompt_overrides.to_dict()
        else:
            prompt_overrides = self.prompt_overrides

        version_id: None | str | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        elif isinstance(self.version_id, UUID):
            version_id = str(self.version_id)
        else:
            version_id = self.version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_names is not UNSET:
            field_dict["field_names"] = field_names
        if prompt_overrides is not UNSET:
            field_dict["prompt_overrides"] = prompt_overrides
        if version_id is not UNSET:
            field_dict["version_id"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata_filling_playground_schema_prompt_overrides_type_0 import (
            MetadataFillingPlaygroundSchemaPromptOverridesType0,
        )

        d = dict(src_dict)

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

        def _parse_prompt_overrides(
            data: object,
        ) -> MetadataFillingPlaygroundSchemaPromptOverridesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                prompt_overrides_type_0 = (
                    MetadataFillingPlaygroundSchemaPromptOverridesType0.from_dict(data)
                )

                return prompt_overrides_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                MetadataFillingPlaygroundSchemaPromptOverridesType0 | None | Unset, data
            )

        prompt_overrides = _parse_prompt_overrides(d.pop("prompt_overrides", UNSET))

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

        metadata_filling_playground_schema = cls(
            field_names=field_names,
            prompt_overrides=prompt_overrides,
            version_id=version_id,
        )

        metadata_filling_playground_schema.additional_properties = d
        return metadata_filling_playground_schema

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

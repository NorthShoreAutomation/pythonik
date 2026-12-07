from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.output_artifact_type import OutputArtifactType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.output import Output


T = TypeVar("T", bound="OutputArtifact")


@_attrs_define
class OutputArtifact:
    """
    Attributes:
        output (Output):
        directory (None | str | Unset):
        path (None | str | Unset):
        resolution (Any | Unset):
        type_ (None | OutputArtifactType | Unset):
    """

    output: Output
    directory: None | str | Unset = UNSET
    path: None | str | Unset = UNSET
    resolution: Any | Unset = UNSET
    type_: None | OutputArtifactType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        output = self.output.to_dict()

        directory: None | str | Unset
        if isinstance(self.directory, Unset):
            directory = UNSET
        else:
            directory = self.directory

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        resolution = self.resolution

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, OutputArtifactType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "output": output,
            }
        )
        if directory is not UNSET:
            field_dict["directory"] = directory
        if path is not UNSET:
            field_dict["path"] = path
        if resolution is not UNSET:
            field_dict["resolution"] = resolution
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.output import Output

        d = dict(src_dict)
        output = Output.from_dict(d.pop("output"))

        def _parse_directory(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        directory = _parse_directory(d.pop("directory", UNSET))

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        resolution = d.pop("resolution", UNSET)

        def _parse_type_(data: object) -> None | OutputArtifactType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = OutputArtifactType(data)

                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OutputArtifactType | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        output_artifact = cls(
            output=output,
            directory=directory,
            path=path,
            resolution=resolution,
            type_=type_,
        )

        output_artifact.additional_properties = d
        return output_artifact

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.profile_attachment_type import ProfileAttachmentType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.output_artifact import OutputArtifact


T = TypeVar("T", bound="ProfileAttachment")


@_attrs_define
class ProfileAttachment:
    """
    Attributes:
        exit_nodes (list[str]):
        artifacts (list[OutputArtifact] | None | Unset):
        type_ (None | ProfileAttachmentType | Unset):
    """

    exit_nodes: list[str]
    artifacts: list[OutputArtifact] | None | Unset = UNSET
    type_: None | ProfileAttachmentType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exit_nodes = self.exit_nodes

        artifacts: list[dict[str, Any]] | None | Unset
        if isinstance(self.artifacts, Unset):
            artifacts = UNSET
        elif isinstance(self.artifacts, list):
            artifacts = []
            for artifacts_type_0_item_data in self.artifacts:
                artifacts_type_0_item = artifacts_type_0_item_data.to_dict()
                artifacts.append(artifacts_type_0_item)

        else:
            artifacts = self.artifacts

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, ProfileAttachmentType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "exit_nodes": exit_nodes,
            }
        )
        if artifacts is not UNSET:
            field_dict["artifacts"] = artifacts
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.output_artifact import OutputArtifact

        d = dict(src_dict)
        exit_nodes = cast(list[str], d.pop("exit_nodes"))

        def _parse_artifacts(data: object) -> list[OutputArtifact] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                artifacts_type_0 = []
                _artifacts_type_0 = data
                for artifacts_type_0_item_data in _artifacts_type_0:
                    artifacts_type_0_item = OutputArtifact.from_dict(
                        artifacts_type_0_item_data
                    )

                    artifacts_type_0.append(artifacts_type_0_item)

                return artifacts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OutputArtifact] | None | Unset, data)

        artifacts = _parse_artifacts(d.pop("artifacts", UNSET))

        def _parse_type_(data: object) -> None | ProfileAttachmentType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = ProfileAttachmentType(data)

                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProfileAttachmentType | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        profile_attachment = cls(
            exit_nodes=exit_nodes,
            artifacts=artifacts,
            type_=type_,
        )

        profile_attachment.additional_properties = d
        return profile_attachment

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

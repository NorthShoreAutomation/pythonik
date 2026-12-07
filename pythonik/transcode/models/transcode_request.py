from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.transcode_request_type import TranscodeRequestType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.edit_proxy_profile import EditProxyProfile
    from ..models.file_input import FileInput
    from ..models.file_set_input import FileSetInput
    from ..models.inline_settings import InlineSettings
    from ..models.keyframe_profile import KeyframeProfile
    from ..models.media_info_profile import MediaInfoProfile
    from ..models.media_profile import MediaProfile
    from ..models.media_understanding_profile import MediaUnderstandingProfile
    from ..models.profile_group import ProfileGroup
    from ..models.proxy_input import ProxyInput
    from ..models.read_from_transcoder import ReadFromTranscoder
    from ..models.timeline_destination import TimelineDestination
    from ..models.transcription_profile import TranscriptionProfile


T = TypeVar("T", bound="TranscodeRequest")


@_attrs_define
class TranscodeRequest:
    """
    Attributes:
        input_ (FileInput | FileSetInput | ProxyInput):
        profiles (list[EditProxyProfile | KeyframeProfile | MediaInfoProfile | MediaProfile | MediaUnderstandingProfile
            | TranscriptionProfile]):
        settings (InlineSettings | ReadFromTranscoder):
        groups (list[ProfileGroup] | None | Unset):
        job_id (None | str | Unset):
        timeline (None | TimelineDestination | Unset):
        type_ (None | TranscodeRequestType | Unset):
    """

    input_: FileInput | FileSetInput | ProxyInput
    profiles: list[
        EditProxyProfile
        | KeyframeProfile
        | MediaInfoProfile
        | MediaProfile
        | MediaUnderstandingProfile
        | TranscriptionProfile
    ]
    settings: InlineSettings | ReadFromTranscoder
    groups: list[ProfileGroup] | None | Unset = UNSET
    job_id: None | str | Unset = UNSET
    timeline: None | TimelineDestination | Unset = UNSET
    type_: None | TranscodeRequestType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.edit_proxy_profile import EditProxyProfile
        from ..models.file_input import FileInput
        from ..models.file_set_input import FileSetInput
        from ..models.keyframe_profile import KeyframeProfile
        from ..models.media_profile import MediaProfile
        from ..models.media_understanding_profile import MediaUnderstandingProfile
        from ..models.read_from_transcoder import ReadFromTranscoder
        from ..models.timeline_destination import TimelineDestination
        from ..models.transcription_profile import TranscriptionProfile

        input_: dict[str, Any]
        if isinstance(self.input_, FileSetInput):
            input_ = self.input_.to_dict()
        elif isinstance(self.input_, FileInput):
            input_ = self.input_.to_dict()
        else:
            input_ = self.input_.to_dict()

        profiles = []
        for profiles_item_data in self.profiles:
            profiles_item: dict[str, Any]
            if isinstance(profiles_item_data, MediaProfile):
                profiles_item = profiles_item_data.to_dict()
            elif isinstance(profiles_item_data, EditProxyProfile):
                profiles_item = profiles_item_data.to_dict()
            elif isinstance(profiles_item_data, KeyframeProfile):
                profiles_item = profiles_item_data.to_dict()
            elif isinstance(profiles_item_data, TranscriptionProfile):
                profiles_item = profiles_item_data.to_dict()
            elif isinstance(profiles_item_data, MediaUnderstandingProfile):
                profiles_item = profiles_item_data.to_dict()
            else:
                profiles_item = profiles_item_data.to_dict()

            profiles.append(profiles_item)

        settings: dict[str, Any]
        if isinstance(self.settings, ReadFromTranscoder):
            settings = self.settings.to_dict()
        else:
            settings = self.settings.to_dict()

        groups: list[dict[str, Any]] | None | Unset
        if isinstance(self.groups, Unset):
            groups = UNSET
        elif isinstance(self.groups, list):
            groups = []
            for groups_type_0_item_data in self.groups:
                groups_type_0_item = groups_type_0_item_data.to_dict()
                groups.append(groups_type_0_item)

        else:
            groups = self.groups

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        else:
            job_id = self.job_id

        timeline: dict[str, Any] | None | Unset
        if isinstance(self.timeline, Unset):
            timeline = UNSET
        elif isinstance(self.timeline, TimelineDestination):
            timeline = self.timeline.to_dict()
        else:
            timeline = self.timeline

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, TranscodeRequestType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "input": input_,
                "profiles": profiles,
                "settings": settings,
            }
        )
        if groups is not UNSET:
            field_dict["groups"] = groups
        if job_id is not UNSET:
            field_dict["job_id"] = job_id
        if timeline is not UNSET:
            field_dict["timeline"] = timeline
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.edit_proxy_profile import EditProxyProfile
        from ..models.file_input import FileInput
        from ..models.file_set_input import FileSetInput
        from ..models.inline_settings import InlineSettings
        from ..models.keyframe_profile import KeyframeProfile
        from ..models.media_info_profile import MediaInfoProfile
        from ..models.media_profile import MediaProfile
        from ..models.media_understanding_profile import MediaUnderstandingProfile
        from ..models.profile_group import ProfileGroup
        from ..models.proxy_input import ProxyInput
        from ..models.read_from_transcoder import ReadFromTranscoder
        from ..models.timeline_destination import TimelineDestination
        from ..models.transcription_profile import TranscriptionProfile

        d = dict(src_dict)

        def _parse_input_(data: object) -> FileInput | FileSetInput | ProxyInput:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_transcode_request_input_type_0 = (
                    FileSetInput.from_dict(data)
                )

                return componentsschemas_transcode_request_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_transcode_request_input_type_1 = FileInput.from_dict(
                    data
                )

                return componentsschemas_transcode_request_input_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_transcode_request_input_type_2 = ProxyInput.from_dict(
                data
            )

            return componentsschemas_transcode_request_input_type_2

        input_ = _parse_input_(d.pop("input"))

        profiles = []
        _profiles = d.pop("profiles")
        for profiles_item_data in _profiles:

            def _parse_profiles_item(
                data: object,
            ) -> (
                EditProxyProfile
                | KeyframeProfile
                | MediaInfoProfile
                | MediaProfile
                | MediaUnderstandingProfile
                | TranscriptionProfile
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_transcode_request_profiles_type_0 = (
                        MediaProfile.from_dict(data)
                    )

                    return componentsschemas_transcode_request_profiles_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_transcode_request_profiles_type_1 = (
                        EditProxyProfile.from_dict(data)
                    )

                    return componentsschemas_transcode_request_profiles_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_transcode_request_profiles_type_2 = (
                        KeyframeProfile.from_dict(data)
                    )

                    return componentsschemas_transcode_request_profiles_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_transcode_request_profiles_type_3 = (
                        TranscriptionProfile.from_dict(data)
                    )

                    return componentsschemas_transcode_request_profiles_type_3
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_transcode_request_profiles_type_4 = (
                        MediaUnderstandingProfile.from_dict(data)
                    )

                    return componentsschemas_transcode_request_profiles_type_4
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_transcode_request_profiles_type_5 = (
                    MediaInfoProfile.from_dict(data)
                )

                return componentsschemas_transcode_request_profiles_type_5

            profiles_item = _parse_profiles_item(profiles_item_data)

            profiles.append(profiles_item)

        def _parse_settings(data: object) -> InlineSettings | ReadFromTranscoder:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_transcode_request_settings_type_0 = (
                    ReadFromTranscoder.from_dict(data)
                )

                return componentsschemas_transcode_request_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_transcode_request_settings_type_1 = (
                InlineSettings.from_dict(data)
            )

            return componentsschemas_transcode_request_settings_type_1

        settings = _parse_settings(d.pop("settings"))

        def _parse_groups(data: object) -> list[ProfileGroup] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                groups_type_0 = []
                _groups_type_0 = data
                for groups_type_0_item_data in _groups_type_0:
                    groups_type_0_item = ProfileGroup.from_dict(groups_type_0_item_data)

                    groups_type_0.append(groups_type_0_item)

                return groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProfileGroup] | None | Unset, data)

        groups = _parse_groups(d.pop("groups", UNSET))

        def _parse_job_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_id = _parse_job_id(d.pop("job_id", UNSET))

        def _parse_timeline(data: object) -> None | TimelineDestination | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                timeline_type_1 = TimelineDestination.from_dict(data)

                return timeline_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TimelineDestination | Unset, data)

        timeline = _parse_timeline(d.pop("timeline", UNSET))

        def _parse_type_(data: object) -> None | TranscodeRequestType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = TranscodeRequestType(data)

                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TranscodeRequestType | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        transcode_request = cls(
            input_=input_,
            profiles=profiles,
            settings=settings,
            groups=groups,
            job_id=job_id,
            timeline=timeline,
            type_=type_,
        )

        transcode_request.additional_properties = d
        return transcode_request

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SemanticVisualSchema")


@_attrs_define
class SemanticVisualSchema:
    """
    Attributes:
        actions (list[str] | None | Unset):
        camera_angle (list[str] | None | Unset):
        camera_coverage (None | str | Unset):
        camera_label (None | str | Unset):
        camera_movement (list[str] | None | Unset):
        camera_pan_direction (None | str | Unset):
        camera_roll (list[str] | None | Unset):
        camera_speed (None | str | Unset):
        camera_stability (None | str | Unset):
        camera_tilt_direction (None | str | Unset):
        camera_viewpoint (list[str] | None | Unset):
        camera_zoom_direction (None | str | Unset):
        chroma (None | str | Unset):
        color_temperature (None | str | Unset):
        contrast (None | str | Unset):
        cut_reasons (list[str] | None | Unset):
        dog_breed (list[str] | None | Unset):
        dominant_hue (None | str | Unset):
        embedding (None | str | Unset):
        embedding_dim (int | None | Unset):
        embedding_encoding (None | str | Unset):
        embedding_model (None | str | Unset):
        embedding_model_version (None | str | Unset):
        facial_expression (list[str] | None | Unset):
        keyframe_milliseconds (int | None | Unset):
        labels_version (None | str | Unset):
        light_angle (None | str | Unset):
        lighting_key (None | str | Unset):
        lighting_level (None | str | Unset):
        locations (list[str] | None | Unset):
        logos (list[str] | None | Unset):
        motion_level (None | str | Unset):
        objects (list[str] | None | Unset):
        pace (None | str | Unset):
        palette_colors (list[str] | None | Unset):
        palette_proportions (list[float] | None | Unset):
        people_age_range (list[str] | None | Unset):
        people_bucket (list[str] | None | Unset):
        quality (None | str | Unset):
        saturation (None | str | Unset):
        scene_count (int | None | Unset):
        season (list[str] | None | Unset):
        sensitive_content (list[str] | None | Unset):
        setting (list[str] | None | Unset):
        setting_root (None | str | Unset):
        shot_scale (list[str] | None | Unset):
        skipped_steps (list[str] | None | Unset):
        sport_type (list[str] | None | Unset):
        time_of_day (list[str] | None | Unset):
        time_of_day_confidence (float | None | Unset):
        track_id (None | str | Unset):
        weather (list[str] | None | Unset):
    """

    actions: list[str] | None | Unset = UNSET
    camera_angle: list[str] | None | Unset = UNSET
    camera_coverage: None | str | Unset = UNSET
    camera_label: None | str | Unset = UNSET
    camera_movement: list[str] | None | Unset = UNSET
    camera_pan_direction: None | str | Unset = UNSET
    camera_roll: list[str] | None | Unset = UNSET
    camera_speed: None | str | Unset = UNSET
    camera_stability: None | str | Unset = UNSET
    camera_tilt_direction: None | str | Unset = UNSET
    camera_viewpoint: list[str] | None | Unset = UNSET
    camera_zoom_direction: None | str | Unset = UNSET
    chroma: None | str | Unset = UNSET
    color_temperature: None | str | Unset = UNSET
    contrast: None | str | Unset = UNSET
    cut_reasons: list[str] | None | Unset = UNSET
    dog_breed: list[str] | None | Unset = UNSET
    dominant_hue: None | str | Unset = UNSET
    embedding: None | str | Unset = UNSET
    embedding_dim: int | None | Unset = UNSET
    embedding_encoding: None | str | Unset = UNSET
    embedding_model: None | str | Unset = UNSET
    embedding_model_version: None | str | Unset = UNSET
    facial_expression: list[str] | None | Unset = UNSET
    keyframe_milliseconds: int | None | Unset = UNSET
    labels_version: None | str | Unset = UNSET
    light_angle: None | str | Unset = UNSET
    lighting_key: None | str | Unset = UNSET
    lighting_level: None | str | Unset = UNSET
    locations: list[str] | None | Unset = UNSET
    logos: list[str] | None | Unset = UNSET
    motion_level: None | str | Unset = UNSET
    objects: list[str] | None | Unset = UNSET
    pace: None | str | Unset = UNSET
    palette_colors: list[str] | None | Unset = UNSET
    palette_proportions: list[float] | None | Unset = UNSET
    people_age_range: list[str] | None | Unset = UNSET
    people_bucket: list[str] | None | Unset = UNSET
    quality: None | str | Unset = UNSET
    saturation: None | str | Unset = UNSET
    scene_count: int | None | Unset = UNSET
    season: list[str] | None | Unset = UNSET
    sensitive_content: list[str] | None | Unset = UNSET
    setting: list[str] | None | Unset = UNSET
    setting_root: None | str | Unset = UNSET
    shot_scale: list[str] | None | Unset = UNSET
    skipped_steps: list[str] | None | Unset = UNSET
    sport_type: list[str] | None | Unset = UNSET
    time_of_day: list[str] | None | Unset = UNSET
    time_of_day_confidence: float | None | Unset = UNSET
    track_id: None | str | Unset = UNSET
    weather: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        actions: list[str] | None | Unset
        if isinstance(self.actions, Unset):
            actions = UNSET
        elif isinstance(self.actions, list):
            actions = self.actions

        else:
            actions = self.actions

        camera_angle: list[str] | None | Unset
        if isinstance(self.camera_angle, Unset):
            camera_angle = UNSET
        elif isinstance(self.camera_angle, list):
            camera_angle = self.camera_angle

        else:
            camera_angle = self.camera_angle

        camera_coverage: None | str | Unset
        if isinstance(self.camera_coverage, Unset):
            camera_coverage = UNSET
        else:
            camera_coverage = self.camera_coverage

        camera_label: None | str | Unset
        if isinstance(self.camera_label, Unset):
            camera_label = UNSET
        else:
            camera_label = self.camera_label

        camera_movement: list[str] | None | Unset
        if isinstance(self.camera_movement, Unset):
            camera_movement = UNSET
        elif isinstance(self.camera_movement, list):
            camera_movement = self.camera_movement

        else:
            camera_movement = self.camera_movement

        camera_pan_direction: None | str | Unset
        if isinstance(self.camera_pan_direction, Unset):
            camera_pan_direction = UNSET
        else:
            camera_pan_direction = self.camera_pan_direction

        camera_roll: list[str] | None | Unset
        if isinstance(self.camera_roll, Unset):
            camera_roll = UNSET
        elif isinstance(self.camera_roll, list):
            camera_roll = self.camera_roll

        else:
            camera_roll = self.camera_roll

        camera_speed: None | str | Unset
        if isinstance(self.camera_speed, Unset):
            camera_speed = UNSET
        else:
            camera_speed = self.camera_speed

        camera_stability: None | str | Unset
        if isinstance(self.camera_stability, Unset):
            camera_stability = UNSET
        else:
            camera_stability = self.camera_stability

        camera_tilt_direction: None | str | Unset
        if isinstance(self.camera_tilt_direction, Unset):
            camera_tilt_direction = UNSET
        else:
            camera_tilt_direction = self.camera_tilt_direction

        camera_viewpoint: list[str] | None | Unset
        if isinstance(self.camera_viewpoint, Unset):
            camera_viewpoint = UNSET
        elif isinstance(self.camera_viewpoint, list):
            camera_viewpoint = self.camera_viewpoint

        else:
            camera_viewpoint = self.camera_viewpoint

        camera_zoom_direction: None | str | Unset
        if isinstance(self.camera_zoom_direction, Unset):
            camera_zoom_direction = UNSET
        else:
            camera_zoom_direction = self.camera_zoom_direction

        chroma: None | str | Unset
        if isinstance(self.chroma, Unset):
            chroma = UNSET
        else:
            chroma = self.chroma

        color_temperature: None | str | Unset
        if isinstance(self.color_temperature, Unset):
            color_temperature = UNSET
        else:
            color_temperature = self.color_temperature

        contrast: None | str | Unset
        if isinstance(self.contrast, Unset):
            contrast = UNSET
        else:
            contrast = self.contrast

        cut_reasons: list[str] | None | Unset
        if isinstance(self.cut_reasons, Unset):
            cut_reasons = UNSET
        elif isinstance(self.cut_reasons, list):
            cut_reasons = self.cut_reasons

        else:
            cut_reasons = self.cut_reasons

        dog_breed: list[str] | None | Unset
        if isinstance(self.dog_breed, Unset):
            dog_breed = UNSET
        elif isinstance(self.dog_breed, list):
            dog_breed = self.dog_breed

        else:
            dog_breed = self.dog_breed

        dominant_hue: None | str | Unset
        if isinstance(self.dominant_hue, Unset):
            dominant_hue = UNSET
        else:
            dominant_hue = self.dominant_hue

        embedding: None | str | Unset
        if isinstance(self.embedding, Unset):
            embedding = UNSET
        else:
            embedding = self.embedding

        embedding_dim: int | None | Unset
        if isinstance(self.embedding_dim, Unset):
            embedding_dim = UNSET
        else:
            embedding_dim = self.embedding_dim

        embedding_encoding: None | str | Unset
        if isinstance(self.embedding_encoding, Unset):
            embedding_encoding = UNSET
        else:
            embedding_encoding = self.embedding_encoding

        embedding_model: None | str | Unset
        if isinstance(self.embedding_model, Unset):
            embedding_model = UNSET
        else:
            embedding_model = self.embedding_model

        embedding_model_version: None | str | Unset
        if isinstance(self.embedding_model_version, Unset):
            embedding_model_version = UNSET
        else:
            embedding_model_version = self.embedding_model_version

        facial_expression: list[str] | None | Unset
        if isinstance(self.facial_expression, Unset):
            facial_expression = UNSET
        elif isinstance(self.facial_expression, list):
            facial_expression = self.facial_expression

        else:
            facial_expression = self.facial_expression

        keyframe_milliseconds: int | None | Unset
        if isinstance(self.keyframe_milliseconds, Unset):
            keyframe_milliseconds = UNSET
        else:
            keyframe_milliseconds = self.keyframe_milliseconds

        labels_version: None | str | Unset
        if isinstance(self.labels_version, Unset):
            labels_version = UNSET
        else:
            labels_version = self.labels_version

        light_angle: None | str | Unset
        if isinstance(self.light_angle, Unset):
            light_angle = UNSET
        else:
            light_angle = self.light_angle

        lighting_key: None | str | Unset
        if isinstance(self.lighting_key, Unset):
            lighting_key = UNSET
        else:
            lighting_key = self.lighting_key

        lighting_level: None | str | Unset
        if isinstance(self.lighting_level, Unset):
            lighting_level = UNSET
        else:
            lighting_level = self.lighting_level

        locations: list[str] | None | Unset
        if isinstance(self.locations, Unset):
            locations = UNSET
        elif isinstance(self.locations, list):
            locations = self.locations

        else:
            locations = self.locations

        logos: list[str] | None | Unset
        if isinstance(self.logos, Unset):
            logos = UNSET
        elif isinstance(self.logos, list):
            logos = self.logos

        else:
            logos = self.logos

        motion_level: None | str | Unset
        if isinstance(self.motion_level, Unset):
            motion_level = UNSET
        else:
            motion_level = self.motion_level

        objects: list[str] | None | Unset
        if isinstance(self.objects, Unset):
            objects = UNSET
        elif isinstance(self.objects, list):
            objects = self.objects

        else:
            objects = self.objects

        pace: None | str | Unset
        if isinstance(self.pace, Unset):
            pace = UNSET
        else:
            pace = self.pace

        palette_colors: list[str] | None | Unset
        if isinstance(self.palette_colors, Unset):
            palette_colors = UNSET
        elif isinstance(self.palette_colors, list):
            palette_colors = self.palette_colors

        else:
            palette_colors = self.palette_colors

        palette_proportions: list[float] | None | Unset
        if isinstance(self.palette_proportions, Unset):
            palette_proportions = UNSET
        elif isinstance(self.palette_proportions, list):
            palette_proportions = self.palette_proportions

        else:
            palette_proportions = self.palette_proportions

        people_age_range: list[str] | None | Unset
        if isinstance(self.people_age_range, Unset):
            people_age_range = UNSET
        elif isinstance(self.people_age_range, list):
            people_age_range = self.people_age_range

        else:
            people_age_range = self.people_age_range

        people_bucket: list[str] | None | Unset
        if isinstance(self.people_bucket, Unset):
            people_bucket = UNSET
        elif isinstance(self.people_bucket, list):
            people_bucket = self.people_bucket

        else:
            people_bucket = self.people_bucket

        quality: None | str | Unset
        if isinstance(self.quality, Unset):
            quality = UNSET
        else:
            quality = self.quality

        saturation: None | str | Unset
        if isinstance(self.saturation, Unset):
            saturation = UNSET
        else:
            saturation = self.saturation

        scene_count: int | None | Unset
        if isinstance(self.scene_count, Unset):
            scene_count = UNSET
        else:
            scene_count = self.scene_count

        season: list[str] | None | Unset
        if isinstance(self.season, Unset):
            season = UNSET
        elif isinstance(self.season, list):
            season = self.season

        else:
            season = self.season

        sensitive_content: list[str] | None | Unset
        if isinstance(self.sensitive_content, Unset):
            sensitive_content = UNSET
        elif isinstance(self.sensitive_content, list):
            sensitive_content = self.sensitive_content

        else:
            sensitive_content = self.sensitive_content

        setting: list[str] | None | Unset
        if isinstance(self.setting, Unset):
            setting = UNSET
        elif isinstance(self.setting, list):
            setting = self.setting

        else:
            setting = self.setting

        setting_root: None | str | Unset
        if isinstance(self.setting_root, Unset):
            setting_root = UNSET
        else:
            setting_root = self.setting_root

        shot_scale: list[str] | None | Unset
        if isinstance(self.shot_scale, Unset):
            shot_scale = UNSET
        elif isinstance(self.shot_scale, list):
            shot_scale = self.shot_scale

        else:
            shot_scale = self.shot_scale

        skipped_steps: list[str] | None | Unset
        if isinstance(self.skipped_steps, Unset):
            skipped_steps = UNSET
        elif isinstance(self.skipped_steps, list):
            skipped_steps = self.skipped_steps

        else:
            skipped_steps = self.skipped_steps

        sport_type: list[str] | None | Unset
        if isinstance(self.sport_type, Unset):
            sport_type = UNSET
        elif isinstance(self.sport_type, list):
            sport_type = self.sport_type

        else:
            sport_type = self.sport_type

        time_of_day: list[str] | None | Unset
        if isinstance(self.time_of_day, Unset):
            time_of_day = UNSET
        elif isinstance(self.time_of_day, list):
            time_of_day = self.time_of_day

        else:
            time_of_day = self.time_of_day

        time_of_day_confidence: float | None | Unset
        if isinstance(self.time_of_day_confidence, Unset):
            time_of_day_confidence = UNSET
        else:
            time_of_day_confidence = self.time_of_day_confidence

        track_id: None | str | Unset
        if isinstance(self.track_id, Unset):
            track_id = UNSET
        else:
            track_id = self.track_id

        weather: list[str] | None | Unset
        if isinstance(self.weather, Unset):
            weather = UNSET
        elif isinstance(self.weather, list):
            weather = self.weather

        else:
            weather = self.weather

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if actions is not UNSET:
            field_dict["actions"] = actions
        if camera_angle is not UNSET:
            field_dict["camera_angle"] = camera_angle
        if camera_coverage is not UNSET:
            field_dict["camera_coverage"] = camera_coverage
        if camera_label is not UNSET:
            field_dict["camera_label"] = camera_label
        if camera_movement is not UNSET:
            field_dict["camera_movement"] = camera_movement
        if camera_pan_direction is not UNSET:
            field_dict["camera_pan_direction"] = camera_pan_direction
        if camera_roll is not UNSET:
            field_dict["camera_roll"] = camera_roll
        if camera_speed is not UNSET:
            field_dict["camera_speed"] = camera_speed
        if camera_stability is not UNSET:
            field_dict["camera_stability"] = camera_stability
        if camera_tilt_direction is not UNSET:
            field_dict["camera_tilt_direction"] = camera_tilt_direction
        if camera_viewpoint is not UNSET:
            field_dict["camera_viewpoint"] = camera_viewpoint
        if camera_zoom_direction is not UNSET:
            field_dict["camera_zoom_direction"] = camera_zoom_direction
        if chroma is not UNSET:
            field_dict["chroma"] = chroma
        if color_temperature is not UNSET:
            field_dict["color_temperature"] = color_temperature
        if contrast is not UNSET:
            field_dict["contrast"] = contrast
        if cut_reasons is not UNSET:
            field_dict["cut_reasons"] = cut_reasons
        if dog_breed is not UNSET:
            field_dict["dog_breed"] = dog_breed
        if dominant_hue is not UNSET:
            field_dict["dominant_hue"] = dominant_hue
        if embedding is not UNSET:
            field_dict["embedding"] = embedding
        if embedding_dim is not UNSET:
            field_dict["embedding_dim"] = embedding_dim
        if embedding_encoding is not UNSET:
            field_dict["embedding_encoding"] = embedding_encoding
        if embedding_model is not UNSET:
            field_dict["embedding_model"] = embedding_model
        if embedding_model_version is not UNSET:
            field_dict["embedding_model_version"] = embedding_model_version
        if facial_expression is not UNSET:
            field_dict["facial_expression"] = facial_expression
        if keyframe_milliseconds is not UNSET:
            field_dict["keyframe_milliseconds"] = keyframe_milliseconds
        if labels_version is not UNSET:
            field_dict["labels_version"] = labels_version
        if light_angle is not UNSET:
            field_dict["light_angle"] = light_angle
        if lighting_key is not UNSET:
            field_dict["lighting_key"] = lighting_key
        if lighting_level is not UNSET:
            field_dict["lighting_level"] = lighting_level
        if locations is not UNSET:
            field_dict["locations"] = locations
        if logos is not UNSET:
            field_dict["logos"] = logos
        if motion_level is not UNSET:
            field_dict["motion_level"] = motion_level
        if objects is not UNSET:
            field_dict["objects"] = objects
        if pace is not UNSET:
            field_dict["pace"] = pace
        if palette_colors is not UNSET:
            field_dict["palette_colors"] = palette_colors
        if palette_proportions is not UNSET:
            field_dict["palette_proportions"] = palette_proportions
        if people_age_range is not UNSET:
            field_dict["people_age_range"] = people_age_range
        if people_bucket is not UNSET:
            field_dict["people_bucket"] = people_bucket
        if quality is not UNSET:
            field_dict["quality"] = quality
        if saturation is not UNSET:
            field_dict["saturation"] = saturation
        if scene_count is not UNSET:
            field_dict["scene_count"] = scene_count
        if season is not UNSET:
            field_dict["season"] = season
        if sensitive_content is not UNSET:
            field_dict["sensitive_content"] = sensitive_content
        if setting is not UNSET:
            field_dict["setting"] = setting
        if setting_root is not UNSET:
            field_dict["setting_root"] = setting_root
        if shot_scale is not UNSET:
            field_dict["shot_scale"] = shot_scale
        if skipped_steps is not UNSET:
            field_dict["skipped_steps"] = skipped_steps
        if sport_type is not UNSET:
            field_dict["sport_type"] = sport_type
        if time_of_day is not UNSET:
            field_dict["time_of_day"] = time_of_day
        if time_of_day_confidence is not UNSET:
            field_dict["time_of_day_confidence"] = time_of_day_confidence
        if track_id is not UNSET:
            field_dict["track_id"] = track_id
        if weather is not UNSET:
            field_dict["weather"] = weather

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_actions(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                actions_type_0 = cast(list[str], data)

                return actions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        actions = _parse_actions(d.pop("actions", UNSET))

        def _parse_camera_angle(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                camera_angle_type_0 = cast(list[str], data)

                return camera_angle_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        camera_angle = _parse_camera_angle(d.pop("camera_angle", UNSET))

        def _parse_camera_coverage(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        camera_coverage = _parse_camera_coverage(d.pop("camera_coverage", UNSET))

        def _parse_camera_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        camera_label = _parse_camera_label(d.pop("camera_label", UNSET))

        def _parse_camera_movement(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                camera_movement_type_0 = cast(list[str], data)

                return camera_movement_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        camera_movement = _parse_camera_movement(d.pop("camera_movement", UNSET))

        def _parse_camera_pan_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        camera_pan_direction = _parse_camera_pan_direction(
            d.pop("camera_pan_direction", UNSET)
        )

        def _parse_camera_roll(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                camera_roll_type_0 = cast(list[str], data)

                return camera_roll_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        camera_roll = _parse_camera_roll(d.pop("camera_roll", UNSET))

        def _parse_camera_speed(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        camera_speed = _parse_camera_speed(d.pop("camera_speed", UNSET))

        def _parse_camera_stability(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        camera_stability = _parse_camera_stability(d.pop("camera_stability", UNSET))

        def _parse_camera_tilt_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        camera_tilt_direction = _parse_camera_tilt_direction(
            d.pop("camera_tilt_direction", UNSET)
        )

        def _parse_camera_viewpoint(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                camera_viewpoint_type_0 = cast(list[str], data)

                return camera_viewpoint_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        camera_viewpoint = _parse_camera_viewpoint(d.pop("camera_viewpoint", UNSET))

        def _parse_camera_zoom_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        camera_zoom_direction = _parse_camera_zoom_direction(
            d.pop("camera_zoom_direction", UNSET)
        )

        def _parse_chroma(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        chroma = _parse_chroma(d.pop("chroma", UNSET))

        def _parse_color_temperature(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color_temperature = _parse_color_temperature(d.pop("color_temperature", UNSET))

        def _parse_contrast(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contrast = _parse_contrast(d.pop("contrast", UNSET))

        def _parse_cut_reasons(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cut_reasons_type_0 = cast(list[str], data)

                return cut_reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        cut_reasons = _parse_cut_reasons(d.pop("cut_reasons", UNSET))

        def _parse_dog_breed(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                dog_breed_type_0 = cast(list[str], data)

                return dog_breed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        dog_breed = _parse_dog_breed(d.pop("dog_breed", UNSET))

        def _parse_dominant_hue(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dominant_hue = _parse_dominant_hue(d.pop("dominant_hue", UNSET))

        def _parse_embedding(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        embedding = _parse_embedding(d.pop("embedding", UNSET))

        def _parse_embedding_dim(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        embedding_dim = _parse_embedding_dim(d.pop("embedding_dim", UNSET))

        def _parse_embedding_encoding(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        embedding_encoding = _parse_embedding_encoding(
            d.pop("embedding_encoding", UNSET)
        )

        def _parse_embedding_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        embedding_model = _parse_embedding_model(d.pop("embedding_model", UNSET))

        def _parse_embedding_model_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        embedding_model_version = _parse_embedding_model_version(
            d.pop("embedding_model_version", UNSET)
        )

        def _parse_facial_expression(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                facial_expression_type_0 = cast(list[str], data)

                return facial_expression_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        facial_expression = _parse_facial_expression(d.pop("facial_expression", UNSET))

        def _parse_keyframe_milliseconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        keyframe_milliseconds = _parse_keyframe_milliseconds(
            d.pop("keyframe_milliseconds", UNSET)
        )

        def _parse_labels_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        labels_version = _parse_labels_version(d.pop("labels_version", UNSET))

        def _parse_light_angle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        light_angle = _parse_light_angle(d.pop("light_angle", UNSET))

        def _parse_lighting_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lighting_key = _parse_lighting_key(d.pop("lighting_key", UNSET))

        def _parse_lighting_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lighting_level = _parse_lighting_level(d.pop("lighting_level", UNSET))

        def _parse_locations(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                locations_type_0 = cast(list[str], data)

                return locations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        locations = _parse_locations(d.pop("locations", UNSET))

        def _parse_logos(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                logos_type_0 = cast(list[str], data)

                return logos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        logos = _parse_logos(d.pop("logos", UNSET))

        def _parse_motion_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        motion_level = _parse_motion_level(d.pop("motion_level", UNSET))

        def _parse_objects(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                objects_type_0 = cast(list[str], data)

                return objects_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        objects = _parse_objects(d.pop("objects", UNSET))

        def _parse_pace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pace = _parse_pace(d.pop("pace", UNSET))

        def _parse_palette_colors(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                palette_colors_type_0 = cast(list[str], data)

                return palette_colors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        palette_colors = _parse_palette_colors(d.pop("palette_colors", UNSET))

        def _parse_palette_proportions(data: object) -> list[float] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                palette_proportions_type_0 = cast(list[float], data)

                return palette_proportions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[float] | None | Unset, data)

        palette_proportions = _parse_palette_proportions(
            d.pop("palette_proportions", UNSET)
        )

        def _parse_people_age_range(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                people_age_range_type_0 = cast(list[str], data)

                return people_age_range_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        people_age_range = _parse_people_age_range(d.pop("people_age_range", UNSET))

        def _parse_people_bucket(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                people_bucket_type_0 = cast(list[str], data)

                return people_bucket_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        people_bucket = _parse_people_bucket(d.pop("people_bucket", UNSET))

        def _parse_quality(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quality = _parse_quality(d.pop("quality", UNSET))

        def _parse_saturation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saturation = _parse_saturation(d.pop("saturation", UNSET))

        def _parse_scene_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        scene_count = _parse_scene_count(d.pop("scene_count", UNSET))

        def _parse_season(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                season_type_0 = cast(list[str], data)

                return season_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        season = _parse_season(d.pop("season", UNSET))

        def _parse_sensitive_content(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sensitive_content_type_0 = cast(list[str], data)

                return sensitive_content_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        sensitive_content = _parse_sensitive_content(d.pop("sensitive_content", UNSET))

        def _parse_setting(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                setting_type_0 = cast(list[str], data)

                return setting_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        setting = _parse_setting(d.pop("setting", UNSET))

        def _parse_setting_root(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        setting_root = _parse_setting_root(d.pop("setting_root", UNSET))

        def _parse_shot_scale(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shot_scale_type_0 = cast(list[str], data)

                return shot_scale_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        shot_scale = _parse_shot_scale(d.pop("shot_scale", UNSET))

        def _parse_skipped_steps(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                skipped_steps_type_0 = cast(list[str], data)

                return skipped_steps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        skipped_steps = _parse_skipped_steps(d.pop("skipped_steps", UNSET))

        def _parse_sport_type(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sport_type_type_0 = cast(list[str], data)

                return sport_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        sport_type = _parse_sport_type(d.pop("sport_type", UNSET))

        def _parse_time_of_day(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                time_of_day_type_0 = cast(list[str], data)

                return time_of_day_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        time_of_day = _parse_time_of_day(d.pop("time_of_day", UNSET))

        def _parse_time_of_day_confidence(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        time_of_day_confidence = _parse_time_of_day_confidence(
            d.pop("time_of_day_confidence", UNSET)
        )

        def _parse_track_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        track_id = _parse_track_id(d.pop("track_id", UNSET))

        def _parse_weather(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                weather_type_0 = cast(list[str], data)

                return weather_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        weather = _parse_weather(d.pop("weather", UNSET))

        semantic_visual_schema = cls(
            actions=actions,
            camera_angle=camera_angle,
            camera_coverage=camera_coverage,
            camera_label=camera_label,
            camera_movement=camera_movement,
            camera_pan_direction=camera_pan_direction,
            camera_roll=camera_roll,
            camera_speed=camera_speed,
            camera_stability=camera_stability,
            camera_tilt_direction=camera_tilt_direction,
            camera_viewpoint=camera_viewpoint,
            camera_zoom_direction=camera_zoom_direction,
            chroma=chroma,
            color_temperature=color_temperature,
            contrast=contrast,
            cut_reasons=cut_reasons,
            dog_breed=dog_breed,
            dominant_hue=dominant_hue,
            embedding=embedding,
            embedding_dim=embedding_dim,
            embedding_encoding=embedding_encoding,
            embedding_model=embedding_model,
            embedding_model_version=embedding_model_version,
            facial_expression=facial_expression,
            keyframe_milliseconds=keyframe_milliseconds,
            labels_version=labels_version,
            light_angle=light_angle,
            lighting_key=lighting_key,
            lighting_level=lighting_level,
            locations=locations,
            logos=logos,
            motion_level=motion_level,
            objects=objects,
            pace=pace,
            palette_colors=palette_colors,
            palette_proportions=palette_proportions,
            people_age_range=people_age_range,
            people_bucket=people_bucket,
            quality=quality,
            saturation=saturation,
            scene_count=scene_count,
            season=season,
            sensitive_content=sensitive_content,
            setting=setting,
            setting_root=setting_root,
            shot_scale=shot_scale,
            skipped_steps=skipped_steps,
            sport_type=sport_type,
            time_of_day=time_of_day,
            time_of_day_confidence=time_of_day_confidence,
            track_id=track_id,
            weather=weather,
        )

        semantic_visual_schema.additional_properties = d
        return semantic_visual_schema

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

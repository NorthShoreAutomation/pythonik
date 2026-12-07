from enum import Enum


class KeyframeSettingsType(str, Enum):
    KEYFRAME = "keyframe"

    def __str__(self) -> str:
        return str(self.value)

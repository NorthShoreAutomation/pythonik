from enum import Enum


class KeyframeProfileType(str, Enum):
    KEYFRAME = "keyframe"

    def __str__(self) -> str:
        return str(self.value)

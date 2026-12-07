from enum import Enum


class KeyframeImageOutputType(str, Enum):
    KEYFRAME_IMAGE = "keyframe_image"

    def __str__(self) -> str:
        return str(self.value)

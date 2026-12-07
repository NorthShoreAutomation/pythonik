from enum import Enum


class MediaSettingsEncode(str, Enum):
    DEFAULT = "default"
    V1_DEFAULT = "v1_default"

    def __str__(self) -> str:
        return str(self.value)

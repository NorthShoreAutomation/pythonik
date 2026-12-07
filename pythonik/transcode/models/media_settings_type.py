from enum import Enum


class MediaSettingsType(str, Enum):
    VIDEO = "video"

    def __str__(self) -> str:
        return str(self.value)

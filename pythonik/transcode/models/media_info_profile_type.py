from enum import Enum


class MediaInfoProfileType(str, Enum):
    MEDIA_INFO = "media_info"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class MediaUnderstandingProfileType(str, Enum):
    MEDIA_UNDERSTANDING = "media_understanding"

    def __str__(self) -> str:
        return str(self.value)

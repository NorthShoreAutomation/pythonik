from enum import Enum


class MediaOutputDeliveryFormat(str, Enum):
    M3U8 = "m3u8"
    MP4 = "mp4"

    def __str__(self) -> str:
        return str(self.value)

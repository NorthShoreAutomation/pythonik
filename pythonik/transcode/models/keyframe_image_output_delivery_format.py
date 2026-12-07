from enum import Enum


class KeyframeImageOutputDeliveryFormat(str, Enum):
    JPEG = "jpeg"
    JPG = "jpg"
    PNG = "png"

    def __str__(self) -> str:
        return str(self.value)

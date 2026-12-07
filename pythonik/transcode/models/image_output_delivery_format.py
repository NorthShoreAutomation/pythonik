from enum import Enum


class ImageOutputDeliveryFormat(str, Enum):
    JPEG = "jpeg"
    JPG = "jpg"
    PNG = "png"

    def __str__(self) -> str:
        return str(self.value)

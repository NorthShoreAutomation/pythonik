from enum import Enum


class TranscodeRequestType(str, Enum):
    TRANSCODE_REQUEST = "transcode_request"

    def __str__(self) -> str:
        return str(self.value)

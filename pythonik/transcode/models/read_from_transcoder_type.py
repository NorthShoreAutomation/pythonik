from enum import Enum


class ReadFromTranscoderType(str, Enum):
    READ_FROM_TRANSCODER = "read_from_transcoder"

    def __str__(self) -> str:
        return str(self.value)

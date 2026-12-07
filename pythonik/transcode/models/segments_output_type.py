from enum import Enum


class SegmentsOutputType(str, Enum):
    SEGMENTS = "segments"

    def __str__(self) -> str:
        return str(self.value)

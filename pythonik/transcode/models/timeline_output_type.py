from enum import Enum


class TimelineOutputType(str, Enum):
    TIMELINE = "timeline"

    def __str__(self) -> str:
        return str(self.value)

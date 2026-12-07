from enum import Enum


class TimelineDestinationOnExisting(str, Enum):
    REPLACE = "replace"

    def __str__(self) -> str:
        return str(self.value)

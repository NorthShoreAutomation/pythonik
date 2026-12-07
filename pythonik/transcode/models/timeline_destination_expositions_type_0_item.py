from enum import Enum


class TimelineDestinationExpositionsType0Item(str, Enum):
    WILDMOKA = "wildmoka"

    def __str__(self) -> str:
        return str(self.value)

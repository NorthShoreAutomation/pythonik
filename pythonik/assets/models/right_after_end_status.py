from enum import Enum


class RightAfterEndStatus(str, Enum):
    EXPIRED = "EXPIRED"
    LIMITED_USAGE = "LIMITED_USAGE"

    def __str__(self) -> str:
        return str(self.value)

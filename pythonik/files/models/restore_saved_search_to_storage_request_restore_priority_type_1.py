from enum import Enum


class RestoreSavedSearchToStorageRequestRestorePriorityType1(str, Enum):
    HIGH = "HIGH"
    LOW = "LOW"
    MID = "MID"

    def __str__(self) -> str:
        return str(self.value)

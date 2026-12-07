from enum import Enum


class RestoreCollectionToStorageRequestRestorePriorityType1(str, Enum):
    HIGH = "HIGH"
    LOW = "LOW"
    MID = "MID"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class BulkFaceStatusUpdateSchemaStatus(str, Enum):
    LOW_CONFIDENCE = "LOW_CONFIDENCE"
    USER_CONFIRMED = "USER_CONFIRMED"

    def __str__(self) -> str:
        return str(self.value)

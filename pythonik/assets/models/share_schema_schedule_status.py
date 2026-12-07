from enum import Enum


class ShareSchemaScheduleStatus(str, Enum):
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    SCHEDULED = "SCHEDULED"

    def __str__(self) -> str:
        return str(self.value)

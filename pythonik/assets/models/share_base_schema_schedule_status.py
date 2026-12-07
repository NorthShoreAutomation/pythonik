from enum import Enum


class ShareBaseSchemaScheduleStatus(str, Enum):
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    SCHEDULED = "SCHEDULED"

    def __str__(self) -> str:
        return str(self.value)

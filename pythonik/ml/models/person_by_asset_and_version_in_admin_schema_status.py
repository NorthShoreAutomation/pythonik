from enum import Enum


class PersonByAssetAndVersionInAdminSchemaStatus(str, Enum):
    LOW_CONFIDENCE = "LOW_CONFIDENCE"
    NEW = "NEW"
    SYSTEM_CONFIRMED = "SYSTEM_CONFIRMED"
    UNCONFIRMED = "UNCONFIRMED"
    USER_CONFIRMED = "USER_CONFIRMED"

    def __str__(self) -> str:
        return str(self.value)

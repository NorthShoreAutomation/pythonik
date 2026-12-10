from enum import Enum


class RightsSummarySchemaStatus(str, Enum):
    EXPIRED = "EXPIRED"
    LIMITED_USAGE = "LIMITED_USAGE"

    def __str__(self) -> str:
        return str(self.value)

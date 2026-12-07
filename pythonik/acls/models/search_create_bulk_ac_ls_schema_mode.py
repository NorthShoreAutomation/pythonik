from enum import Enum


class SearchCreateBulkACLsSchemaMode(str, Enum):
    APPEND = "APPEND"
    OVERWRITE = "OVERWRITE"

    def __str__(self) -> str:
        return str(self.value)

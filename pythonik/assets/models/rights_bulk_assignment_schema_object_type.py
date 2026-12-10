from enum import Enum


class RightsBulkAssignmentSchemaObjectType(str, Enum):
    ASSETS = "assets"

    def __str__(self) -> str:
        return str(self.value)

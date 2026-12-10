from enum import Enum


class RightsBulkAssignmentSchemaAction(str, Enum):
    ASSIGN = "assign"
    UNASSIGN = "unassign"

    def __str__(self) -> str:
        return str(self.value)

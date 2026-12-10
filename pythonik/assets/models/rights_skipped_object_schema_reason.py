from enum import Enum


class RightsSkippedObjectSchemaReason(str, Enum):
    NOT_ASSIGNED = "not_assigned"
    NOT_FOUND = "not_found"
    PERMISSION_DENIED = "permission_denied"
    RIGHTS_STATUS = "rights_status"

    def __str__(self) -> str:
        return str(self.value)

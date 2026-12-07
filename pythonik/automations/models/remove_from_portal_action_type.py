from enum import Enum


class RemoveFromPortalActionType(str, Enum):
    REMOVE_FROM_PORTAL = "REMOVE_FROM_PORTAL"

    def __str__(self) -> str:
        return str(self.value)

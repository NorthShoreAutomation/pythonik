from enum import Enum


class RemoveFromPortalActionSchemaType(str, Enum):
    REMOVE_FROM_PORTAL = "REMOVE_FROM_PORTAL"

    def __str__(self) -> str:
        return str(self.value)

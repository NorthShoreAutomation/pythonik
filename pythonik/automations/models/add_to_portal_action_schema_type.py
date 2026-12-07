from enum import Enum


class AddToPortalActionSchemaType(str, Enum):
    ADD_TO_PORTAL = "ADD_TO_PORTAL"

    def __str__(self) -> str:
        return str(self.value)

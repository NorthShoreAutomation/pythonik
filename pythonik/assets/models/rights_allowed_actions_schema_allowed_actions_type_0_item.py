from enum import Enum


class RightsAllowedActionsSchemaAllowedActionsType0Item(str, Enum):
    DOWNLOAD = "download"
    EDIT = "edit"
    PUBLISH = "publish"
    SHARE = "share"
    VIEW = "view"

    def __str__(self) -> str:
        return str(self.value)

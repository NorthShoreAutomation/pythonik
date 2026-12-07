from enum import Enum


class DropboxSettingsSchemaNamespace(str, Enum):
    HOME = "home"
    TEAM = "team"

    def __str__(self) -> str:
        return str(self.value)

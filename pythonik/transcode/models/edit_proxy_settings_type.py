from enum import Enum


class EditProxySettingsType(str, Enum):
    EDIT_PROXY = "edit_proxy"

    def __str__(self) -> str:
        return str(self.value)

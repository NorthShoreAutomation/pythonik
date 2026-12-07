from enum import Enum


class EditProxyProfileType(str, Enum):
    EDIT_PROXY = "edit_proxy"

    def __str__(self) -> str:
        return str(self.value)

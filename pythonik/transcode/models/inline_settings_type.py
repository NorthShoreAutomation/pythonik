from enum import Enum


class InlineSettingsType(str, Enum):
    INLINE = "inline"

    def __str__(self) -> str:
        return str(self.value)

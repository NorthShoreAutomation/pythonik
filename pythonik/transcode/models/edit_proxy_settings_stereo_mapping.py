from enum import Enum


class EditProxySettingsStereoMapping(str, Enum):
    DOWNMIX = "downmix"
    FIRST_TWO = "first_two"

    def __str__(self) -> str:
        return str(self.value)

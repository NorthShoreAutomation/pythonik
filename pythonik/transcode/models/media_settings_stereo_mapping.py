from enum import Enum


class MediaSettingsStereoMapping(str, Enum):
    DOWNMIX = "downmix"
    FIRST_TWO = "first_two"

    def __str__(self) -> str:
        return str(self.value)

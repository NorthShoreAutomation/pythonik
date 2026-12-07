from enum import Enum


class FileInputType(str, Enum):
    FILE = "file"

    def __str__(self) -> str:
        return str(self.value)

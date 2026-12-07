from enum import Enum


class FileSetInputType(str, Enum):
    FILE_SET = "file_set"

    def __str__(self) -> str:
        return str(self.value)

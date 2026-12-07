from enum import Enum


class SourceFormatOutputType(str, Enum):
    SOURCE_FORMAT = "source_format"

    def __str__(self) -> str:
        return str(self.value)

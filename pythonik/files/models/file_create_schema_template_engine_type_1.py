from enum import Enum


class FileCreateSchemaTemplateEngineType1(str, Enum):
    JINJA2 = "JINJA2"
    SIMPLE = "SIMPLE"

    def __str__(self) -> str:
        return str(self.value)

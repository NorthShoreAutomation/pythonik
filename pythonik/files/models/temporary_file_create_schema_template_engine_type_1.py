from enum import Enum


class TemporaryFileCreateSchemaTemplateEngineType1(str, Enum):
    JINJA2 = "JINJA2"
    SIMPLE = "SIMPLE"

    def __str__(self) -> str:
        return str(self.value)

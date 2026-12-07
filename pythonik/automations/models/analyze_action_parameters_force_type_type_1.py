from enum import Enum


class AnalyzeActionParametersForceTypeType1(str, Enum):
    APPEND = "APPEND"
    OVERWRITE = "OVERWRITE"

    def __str__(self) -> str:
        return str(self.value)

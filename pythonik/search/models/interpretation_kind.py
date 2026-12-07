from enum import Enum


class InterpretationKind(str, Enum):
    ADVANCED_SYNTAX = "advanced_syntax"
    AI = "ai"
    ASSET_ID = "asset_id"
    FILENAME = "filename"
    FILEPATH = "filepath"

    def __str__(self) -> str:
        return str(self.value)

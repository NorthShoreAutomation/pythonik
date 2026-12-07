from enum import Enum


class FaceDecisionSchemaDecision(str, Enum):
    DEMOTE = "demote"
    KEEP = "keep"

    def __str__(self) -> str:
        return str(self.value)

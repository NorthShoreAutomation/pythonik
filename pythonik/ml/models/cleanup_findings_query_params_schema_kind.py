from enum import Enum


class CleanupFindingsQueryParamsSchemaKind(str, Enum):
    EMBEDDING_DRIFT = "EMBEDDING_DRIFT"
    FRAGMENT_PAIR = "FRAGMENT_PAIR"
    LEGACY_BOTTOM_K = "LEGACY_BOTTOM_K"
    LOOKALIKE_PAIR = "LOOKALIKE_PAIR"
    OUTLIER_TARGET = "OUTLIER_TARGET"
    SPLIT_CONFIRMED_BY_FRAME = "SPLIT_CONFIRMED_BY_FRAME"
    SPLIT_SUSPECT = "SPLIT_SUSPECT"

    def __str__(self) -> str:
        return str(self.value)

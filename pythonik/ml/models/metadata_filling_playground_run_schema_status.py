from enum import Enum


class MetadataFillingPlaygroundRunSchemaStatus(str, Enum):
    FAILED = "FAILED"
    FINISHED = "FINISHED"
    QUEUED = "QUEUED"
    STARTED = "STARTED"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class OutputArtifactType(str, Enum):
    OUTPUT_ARTIFACT = "output_artifact"

    def __str__(self) -> str:
        return str(self.value)

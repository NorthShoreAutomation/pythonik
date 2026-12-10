from enum import Enum


class AssetKeyframesRequestSchemaProfileSelectionType0Item(str, Enum):
    EDIT_PROXY = "EDIT_PROXY"
    KEYFRAMES = "KEYFRAMES"
    MC_PROXY = "MC_PROXY"
    MEDIA_UNDERSTANDING = "MEDIA_UNDERSTANDING"
    PROXY = "PROXY"
    TRANSCRIPTION = "TRANSCRIPTION"

    def __str__(self) -> str:
        return str(self.value)

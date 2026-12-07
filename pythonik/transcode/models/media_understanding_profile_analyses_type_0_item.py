from enum import Enum


class MediaUnderstandingProfileAnalysesType0Item(str, Enum):
    ENTITIES = "entities"
    FOCUS = "focus"
    SENTIMENT = "sentiment"
    SHOTS = "shots"
    VISUAL = "visual"
    WAVEFORM = "waveform"

    def __str__(self) -> str:
        return str(self.value)

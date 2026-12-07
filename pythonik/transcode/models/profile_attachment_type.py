from enum import Enum


class ProfileAttachmentType(str, Enum):
    PROFILE_ATTACHMENT = "profile_attachment"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum


class OAuthClientRegistrationSchemaTokenEndpointAuthMethod(str, Enum):
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)

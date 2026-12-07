from enum import Enum


class GroupWithRolesElasticSchemaDefaultUserType(str, Enum):
    BROWSE_ONLY = "BROWSE_ONLY"
    POWER = "POWER"
    STANDARD = "STANDARD"

    def __str__(self) -> str:
        return str(self.value)

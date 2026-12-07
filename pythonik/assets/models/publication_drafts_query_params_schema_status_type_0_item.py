from enum import Enum


class PublicationDraftsQueryParamsSchemaStatusType0Item(str, Enum):
    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"

    def __str__(self) -> str:
        return str(self.value)

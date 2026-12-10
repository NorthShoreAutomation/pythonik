from enum import Enum


class SystemSettingPublicSchemaRightsFiltersDisabledType0Item(str, Enum):
    EXPIRY_DATE = "expiry_date"
    NEXT_CHANGE = "next_change"
    RIGHTS_STATUS = "rights_status"
    USAGE_TERMS = "usage_terms"

    def __str__(self) -> str:
        return str(self.value)

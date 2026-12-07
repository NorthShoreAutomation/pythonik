from enum import Enum


class ProxyOutputType(str, Enum):
    PROXY = "proxy"

    def __str__(self) -> str:
        return str(self.value)

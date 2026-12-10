from enum import Enum


class SearchBulkTranscodeSchemaPreferredStorageMethod(str, Enum):
    AZURE = "AZURE"
    B2 = "B2"
    CUSTOM = "CUSTOM"
    DROPBOX = "DROPBOX"
    FILE = "FILE"
    FTP = "FTP"
    GCS = "GCS"
    HTTP = "HTTP"
    LOCAL_S3 = "LOCAL_S3"
    PORTAL = "PORTAL"
    S3 = "S3"
    SFTP = "SFTP"

    def __str__(self) -> str:
        return str(self.value)

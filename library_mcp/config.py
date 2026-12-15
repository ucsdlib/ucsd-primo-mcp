import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    server_name: str
    max_results: int
    primo_base_url: str
    primo_api_key: str
    primo_vid: str
    primo_tab: str
    primo_scope: str
    primo_discovery_url: str
    libguides_api_base: str
    libguides_client_id: str
    libguides_client_secret: str


def get_settings() -> Settings:
    return Settings(
        server_name=os.getenv("SERVER_NAME", "Library Research Toolkit"),
        max_results=int(os.getenv("MAX_RESULT", "50")),
        primo_base_url=os.getenv("PRIMO_BASE_URL", ""),
        primo_api_key=os.getenv("PRIMO_API_KEY", ""),
        primo_vid=os.getenv("PRIMO_VID", ""),
        primo_tab=os.getenv("PRIMO_TAB", ""),
        primo_scope=os.getenv("PRIMO_SCOPE", ""),
        primo_discovery_url=os.getenv("PRIMO_DISCOVERY_URL", ""),
        libguides_api_base=os.getenv("LIBGUIDES_API_BASE", ""),
        libguides_client_id=os.getenv("LIBGUIDES_CLIENT_ID", ""),
        libguides_client_secret=os.getenv("LIBGUIDES_CLIENT_SECRET", ""),
    )

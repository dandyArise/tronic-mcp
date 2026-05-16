import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    host: str = "0.0.0.0"
    port: int = 8000
    log_level: str = "INFO"
    supertonic_api_key: Optional[str] = None
    supertonic_model_path: Optional[str] = None
    mcp_server_name: str = "supertonic-mcp"
    output_dir: str = "data/output"
    cache_dir: str = "data/cache"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

def get_settings() -> Settings:
    return Settings()

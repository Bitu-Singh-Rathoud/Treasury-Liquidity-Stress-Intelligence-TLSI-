from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "TLSI Backend"
    environment: str = Field(default="dev")
    api_prefix: str = "/api/v1"
    database_url: str = Field(default="sqlite:///./tlsi.db")
    rate_limit_requests: int = 120
    rate_limit_window_seconds: int = 60
    default_forecast_horizon_days: int = 7
    min_role: str = "analyst"
    model_registry_path: str = "./artifacts"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="TLSI_",
        case_sensitive=False,
        extra="ignore",
        protected_namespaces=("settings_",),
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()

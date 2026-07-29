from pathlib import Path

from app.core.config import get_settings


class ModelRegistry:
    def __init__(self):
        self.settings = get_settings()

    @property
    def available(self) -> bool:
        return Path(self.settings.model_registry_path).exists()

    def resolve_version(self, model_name: str) -> str:
        prefix = "fallback" if not self.available else "registered"
        return f"{prefix}-{model_name}-v1"

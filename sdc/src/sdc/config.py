"""Runtime configuration, read from environment variables prefixed with ``SDC_``."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SDC_", env_file=".env", extra="ignore")

    aws_region: str = "us-east-1"
    bedrock_model_id: str = "us.anthropic.claude-sonnet-4-5-20250929-v1:0"
    use_mock_llm: bool = True
    max_agent_steps: int = 12
    data_dir: Path = PROJECT_ROOT / "data"
    batch_out_dir: Path = PROJECT_ROOT / "var" / "batch_out"
    batch_in_dir: Path = PROJECT_ROOT / "var" / "batch_in"


@lru_cache
def get_settings() -> Settings:
    return Settings()

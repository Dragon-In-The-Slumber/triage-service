from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Read from environment variables. A missing or invalid value fails at boot."""

    build_version: str = Field(min_length=1)

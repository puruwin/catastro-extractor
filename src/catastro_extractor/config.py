from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    database_url: str = "postgresql://catastro:secret@localhost:5432/catastro_db"
    max_concurrency: int = 3
    max_requests_per_second: float = 0.5
    cooldown_seconds: float = 3600.0
    request_timeout: float = 30.0
    max_retries: int = 5
    retry_min_wait: float = 1.0
    retry_max_wait: float = 60.0
    log_level: str = "INFO"


settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0
    api_key: str = "dev-key"

    model_config = SettingsConfigDict(env_file=".env", env_prefix="")


settings = Settings()


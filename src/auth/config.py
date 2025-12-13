from pydantic_settings import BaseSettings, SettingsConfigDict

from src.auth.constants import API_KEY_HEADER_NAME
from src.config import settings


class AuthConfig(BaseSettings):
    # небольшая абстракция для конфигурации
    # тк микросервис потенциально интегрируется в сеть, где есть собственная авторизация,
    # возможно добавление других способов авторизации
    api_key: str = settings.api_key
    header_name: str = API_KEY_HEADER_NAME

    model_config = SettingsConfigDict(env_file=".env", env_prefix="AUTH_")


auth_config = AuthConfig()


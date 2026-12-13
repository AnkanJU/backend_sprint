
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str
    api_secret_key: str
    max_tags_per_doc: int = 5

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()

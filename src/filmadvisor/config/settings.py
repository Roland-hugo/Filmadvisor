from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",  
    )

    # Key API (TMDB)
    API_KEY: SecretStr

    # Number of pages (can be modified in .env)
    NB_PAGES: int = 50

    LANGUAGE: str = "en"


# Global instance
app_settings = AppSettings()

API_KEY = app_settings.API_KEY.get_secret_value()
NB_PAGES = app_settings.NB_PAGES
LANGUAGE = app_settings.LANGUAGE
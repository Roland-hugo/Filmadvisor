from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True
    )

    # Clé API
    API_KEY: SecretStr

    # Nombre de pages à télécharger (modifiable dans .env)
    NB_PAGES: int = 50

    LANGUAGE: str = "en"       

# Crée l’instance à utiliser dans le projet
app_settings = AppSettings()

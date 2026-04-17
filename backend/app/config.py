from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    port: int = Field(default=5000, alias="PORT")
    mongo_uri: str = Field(default="mongodb://localhost:27017/civixpulse", alias="MONGO_URI")
    db_name: str = Field(default="civixpulse", alias="DB_NAME")
    env: str = Field(default="development", alias="ENV")


settings = Settings()

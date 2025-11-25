from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    openai_api_key: str = Field(..., env="OPENAI_API_KEY")


config = Config()

if __name__ == "__main__":
    print(config.openai_api_key)

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    OPENAI_API_KEY: str = Field(..., env="OPENAI_API_KEY")

    # springboot 서버 url
    # SPRINGBOOT_SERVER_URL: str = Field(..., env="SPRINGBOOT_SERVER_URL")

    # streamlit에 줄 fastapi 서버 url
    FASTAPI_SERVER_URL: str = Field(..., env="FASTAPI_SERVER_URL")


config = Config()

if __name__ == "__main__":
    print(config.OPENAI_API_KEY)

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "ai-bootcamp-project-one"
    environment: str = "development"
    api_key: str = "your_api_key_here"
    llm_model: str = "your_llm_model_here"
    rate_limit: int = 10
    rate_window_seconds: int = 60

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

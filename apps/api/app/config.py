from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    nexusai_env: str = "production"
    redis_url: str = "redis://redis:6379/0"

    stripe_secret_key: str = ""
    stripe_webhook_secret: str = ""
    stripe_price_id: str = ""

    vast_api_key: str = ""
    runpod_api_key: str = ""
    lambda_api_key: str = ""


settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "dev"
    log_level: str = "INFO"

    tradingview_sessionid: str = ""
    tradingview_watchlist_name: str = ""
    tradingview_watchlist_symbols: str = ""

    alert_webhook_url: str = ""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()

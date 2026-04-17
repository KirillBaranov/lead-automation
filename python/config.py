from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Telegram
    TELEGRAM_BOT_TOKEN: str
    TELEGRAM_CHAT_ID: str  # admin chat or group id

    # Google Sheets
    GOOGLE_CREDENTIALS_JSON: str = "credentials.json"
    GOOGLE_SPREADSHEET_ID: str = ""

    # Webhook auth
    WEBHOOK_SECRET: str = "changeme"

    # Polling interval (seconds)
    POLL_INTERVAL: int = 300

    class Config:
        env_file = ".env"


settings = Settings()

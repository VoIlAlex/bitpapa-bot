import os
from urllib.parse import quote


def _required(*names: str) -> None:
    missing = [name for name in names if not os.getenv(name)]
    if missing:
        raise SystemExit(f"Missing required settings: {', '.join(missing)}. Set them in .env, see .env.example.")


_required("POSTGRES_PASSWORD", "JWT_SECRET_KEY", "JWT_REFRESH_SECRET_KEY")


def _postgres_url(scheme: str, database: str) -> str:
    username = quote(os.getenv("POSTGRES_USERNAME") or "postgres", safe="")
    password = quote(os.environ["POSTGRES_PASSWORD"], safe="")
    host = os.getenv("POSTGRES_HOST") or "localhost"
    port = os.getenv("POSTGRES_PORT") or "5432"
    return f"{scheme}://{username}:{password}@{host}:{port}/{database}"


class Config:
    POSTGRES_DB: str = os.getenv("POSTGRES_DB") or "bitpapa_bot"
    POSTGRES_DB_TEST: str = os.getenv("POSTGRES_DB_TEST") or "bitpapa_bot_test"
    POSTGRES_URL: str = _postgres_url("postgresql+asyncpg", POSTGRES_DB)
    POSTGRES_URL_TEST: str = _postgres_url("postgresql+asyncpg", POSTGRES_DB_TEST)
    POSTGRES_URL_SYNC_TEST: str = _postgres_url("postgresql", POSTGRES_DB_TEST)

    REDIS_HOST: str = os.getenv("REDIS_HOST") or "localhost"
    REDIS_PORT: str = os.getenv("REDIS_PORT") or "6379"
    REDIS_URL: str = f"redis://{REDIS_HOST}:{REDIS_PORT}"

    JWT_ALGORITHM: str = "HS256"
    JWT_SECRET_KEY: str = os.environ["JWT_SECRET_KEY"]
    JWT_REFRESH_SECRET_KEY: str = os.environ["JWT_REFRESH_SECRET_KEY"]
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24
    JWT_REFRESH_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 10

    # Only the workers need it: they call require_bitpapa_token() before they start.
    BITPAPA_TOKEN: str | None = os.getenv("BITPAPA_TOKEN")

    MESSAGE_GREETING_DEFAULT_TEMPLATE = "Hi! I'm the bot."
    MESSAGE_BILL_DEFAULT_TEMPLATE = "Your bill: {bill_url}."
    MESSAGE_PAYMENT_FAILED = "Payment failed."
    MESSAGE_PAID_TEMPLATE = "Your payment was approved. Please, wait."
    MESSAGE_WRONG_PHONE_FORMAT = "Wrong phone format."
    MESSAGE_PHONE_SUCCESS = "Phone information saved."

    ALLOWED_PAYMENT_METHOD_CODES = ["QIWI"]

    QIWI_BILL_EXPIRATION_DELTA = 1 * 60 * 60
    QIWI_SITE_ID = os.getenv("QIWI_SITE_ID")
    QIWI_TOKEN = os.getenv("QIWI_TOKEN")

    @staticmethod
    def require_bitpapa_token() -> None:
        _required("BITPAPA_TOKEN")


config = Config()

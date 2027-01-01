from datetime import datetime

from pydantic import BaseModel


class OfferOutput(BaseModel):
    id: int

    number: str
    min_price: float
    beat_price_by: float

    greeting_only: bool
    auto_trade_close: bool

    search_price_limit_min: float
    search_price_limit_max: float
    search_minutes_offline_max: float

    search_amount_limit_min: float
    search_amount_limit_max: float

    current_price: float | None
    current_price_last_updated: datetime | None
    current_price_total_duration: int | None
    current_price_last_request_time: datetime | None
    current_price_last_request_block: int | None

    current_min_price: float | None
    current_min_price_last_updated: datetime | None
    current_min_price_last_response_duration: int | None
    current_min_price_total_duration: int | None
    current_min_price_requests_number: int | None
    current_min_price_found: bool | None

    is_initialized: bool
    init_error: str | None
    is_active: bool

    currency_code: str | None
    crypto_currency_code: str | None

    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

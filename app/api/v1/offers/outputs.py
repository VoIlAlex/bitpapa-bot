from datetime import datetime

from pydantic import BaseModel, ConfigDict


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

    current_price: float | None = None
    current_price_last_updated: datetime | None = None
    current_price_total_duration: int | None = None
    current_price_last_request_time: datetime | None = None
    current_price_last_request_block: int | None = None

    current_min_price: float | None = None
    current_min_price_last_updated: datetime | None = None
    current_min_price_last_response_duration: int | None = None
    current_min_price_total_duration: int | None = None
    current_min_price_requests_number: int | None = None
    current_min_price_found: bool | None = None

    is_initialized: bool
    init_error: str | None = None
    is_active: bool

    currency_code: str | None = None
    crypto_currency_code: str | None = None

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

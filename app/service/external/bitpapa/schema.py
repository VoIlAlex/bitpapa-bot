from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict


class OfferType(Enum):
    SELL = "Ad::Sell"
    BUY = "Ad::Buy"


class Schema(BaseModel):
    # The API may send an id or a code as a number
    model_config = ConfigDict(coerce_numbers_to_str=True)


class SearchOfferUser(Schema):
    id: str
    user_name: str
    online: bool
    last_sign_in_at: datetime

    # TODO: should be handle those parameters
    is_guest: bool
    is_suspicious: bool
    # is_verified: bool


class SearchOffer(Schema):
    id: str
    crypto_currency_code: str
    type: str
    currency_code: str
    payment_method_code: str
    amount_min: float
    amount_max: float
    limit_min: float
    limit_max: float
    is_active: bool
    price: float
    user: SearchOfferUser
    human_id: str | None = None


class SearchOffersResult(Schema):
    page: int
    pages: int
    total: int
    ads: list[SearchOffer]


class TradeConversationMessageUser(Schema):
    id: str
    user_name: str
    online: bool
    last_sign_in_at: datetime


class TradeConversationMessageAttachment(Schema):
    url: str
    content_type: str


class TradeConversationMessage(Schema):
    id: str
    user_id: str
    body: str
    date: datetime
    attachment: TradeConversationMessageAttachment | None = None
    is_read: bool
    external_id: str


class TradeConversationMessageSent(Schema):
    id: str
    body: str
    date: datetime
    attachment: TradeConversationMessageAttachment | None = None
    is_read: bool
    external_id: str


class TradeConversation(Schema):
    messages: list[TradeConversationMessage]


class TradeAd(Schema):
    id: str
    type: str


class TradeContractor(Schema):
    id: str
    user_name: str


class TradeTransaction(Schema):
    url: str | None = None
    txid: str | None = None


class Trade(Schema):
    id: str
    ad: TradeAd
    contractor: TradeContractor
    amount: float
    status: str
    price: float
    cost: float
    created_at: datetime
    conversation_id: str
    completed_at: datetime | None = None
    cancelled_at: datetime | None = None
    paid_confirmed_at: datetime | None = None
    escrow_expired_at: datetime | None = None
    transaction: TradeTransaction
    is_first: bool


class ExchangeRate(Schema):
    currency_code: str
    crypto_currency_code: str
    price: float

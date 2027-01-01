from datetime import datetime
from enum import Enum

from pydantic import BaseModel


class OfferType(Enum):
    SELL = "Ad::Sell"
    BUY = "Ad::Buy"


class SearchOfferUser(BaseModel):
    id: str
    user_name: str
    online: bool
    last_sign_in_at: datetime

    # TODO: should be handle those parameters
    is_guest: bool
    is_suspicious: bool
    # is_verified: bool


class SearchOffer(BaseModel):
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


class SearchOffersResult(BaseModel):
    page: int
    pages: int
    total: int
    ads: list[SearchOffer]


class TradeConversationMessageUser(BaseModel):
    id: str
    user_name: str
    online: bool
    last_sign_in_at: datetime


class TradeConversationMessageAttachment(BaseModel):
    url: str
    content_type: str


class TradeConversationMessage(BaseModel):
    id: str
    user_id: str
    body: str
    date: datetime
    attachment: TradeConversationMessageAttachment | None
    is_read: bool
    external_id: str


class TradeConversationMessageSent(BaseModel):
    id: str
    body: str
    date: datetime
    attachment: TradeConversationMessageAttachment | None
    is_read: bool
    external_id: str


class TradeConversation(BaseModel):
    messages: list[TradeConversationMessage]


class TradeAd(BaseModel):
    id: str
    type: str


class TradeContractor(BaseModel):
    id: str
    user_name: str


class TradeTransaction(BaseModel):
    url: str | None
    txid: str | None


class Trade(BaseModel):
    id: str
    ad: TradeAd
    contractor: TradeContractor
    amount: float
    status: str
    price: float
    cost: float
    created_at: datetime
    conversation_id: str
    completed_at: datetime | None
    cancelled_at: datetime | None
    paid_confirmed_at: datetime | None
    escrow_expired_at: datetime | None
    transaction: TradeTransaction
    is_first: bool


class ExchangeRate(BaseModel):
    currency_code: str
    crypto_currency_code: str
    price: float

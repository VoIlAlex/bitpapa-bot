from datetime import datetime

from pydantic import BaseModel, ConfigDict


class Schema(BaseModel):
    # The API may send an amount as a number
    model_config = ConfigDict(coerce_numbers_to_str=True)


class BillAmount(Schema):
    currency: str
    value: str


class BillStatus(Schema):
    value: str
    changedDateTime: datetime


class BillCustomer(Schema):
    email: str
    phone: str
    account: str


class Bill(Schema):
    siteId: str
    billId: str
    amount: BillAmount
    status: BillStatus
    customer: BillCustomer
    customFields: dict
    comment: str
    creationDateTime: datetime
    expirationDateTime: datetime
    payUrl: str

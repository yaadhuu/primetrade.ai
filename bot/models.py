from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderType(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"
    STOP_LIMIT = "STOP_LIMIT"


class OrderRequest(BaseModel):
    symbol: str
    side: OrderSide
    order_type: OrderType

    quantity: float = Field(gt=0)

    price: Optional[float] = Field(
        default=None,
        gt=0
    )

    stop_price: Optional[float] = Field(
        default=None,
        gt=0
    )
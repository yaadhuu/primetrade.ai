import pytest

from bot.exceptions import ValidationError

from bot.models import (
    OrderRequest,
    OrderType,
    OrderSide
)

from bot.validators import validate_order


def test_limit_order_requires_price():

    order = OrderRequest(
        symbol="BTCUSDT",
        side=OrderSide.BUY,
        order_type=OrderType.LIMIT,
        quantity=0.001
    )

    with pytest.raises(ValidationError):
        validate_order(order)


def test_market_order_rejects_price():

    order = OrderRequest(
        symbol="BTCUSDT",
        side=OrderSide.BUY,
        order_type=OrderType.MARKET,
        quantity=0.001,
        price=50000
    )

    with pytest.raises(ValidationError):
        validate_order(order)


def test_stop_limit_requires_stop_price():

    order = OrderRequest(
        symbol="BTCUSDT",
        side=OrderSide.BUY,
        order_type=OrderType.STOP_LIMIT,
        quantity=0.001,
        price=50000
    )

    with pytest.raises(ValidationError):
        validate_order(order)

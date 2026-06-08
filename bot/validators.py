from bot.models import OrderRequest, OrderType
from bot.exceptions import ValidationError


def validate_order(order: OrderRequest):

    if order.order_type == OrderType.MARKET:

        if order.price is not None:
            raise ValidationError(
                "Price should not be provided for MARKET orders."
            )

        if order.stop_price is not None:
            raise ValidationError(
                "Stop price should not be provided for MARKET orders."
            )

    elif order.order_type == OrderType.LIMIT:

        if order.price is None:
            raise ValidationError(
                "Price is required for LIMIT orders."
            )

    elif order.order_type == OrderType.STOP_LIMIT:

        if order.price is None:
            raise ValidationError(
                "Price is required for STOP_LIMIT orders."
            )

        if order.stop_price is None:
            raise ValidationError(
                "Stop price is required for STOP_LIMIT orders."
            )
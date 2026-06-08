
from bot.models import OrderRequest, OrderType
from bot.validators import validate_order
from bot.client import BinanceFuturesClient
from bot.exceptions import ValidationError
from bot.logging_config import setup_logging

logger = setup_logging()


class OrderService:

    def __init__(self):
        self.client = BinanceFuturesClient()

    def _validate_exchange_rules(
        self,
        order: OrderRequest
    ):

        symbol_info = self.client.get_symbol_info(
            order.symbol
        )

        if not symbol_info:
            raise ValidationError(
                f"Symbol {order.symbol} not found."
            )

        lot_size_filter = next(
            f for f in symbol_info["filters"]
            if f["filterType"] == "LOT_SIZE"
        )

        min_qty = float(
            lot_size_filter["minQty"]
        )

        if order.quantity < min_qty:
            raise ValidationError(
                f"Minimum quantity for "
                f"{order.symbol} is {min_qty}"
            )

    def place_order(
        self,
        order: OrderRequest
    ):

        validate_order(order)

        self._validate_exchange_rules(order)

        request_log = {
            "symbol": order.symbol,
            "side": order.side.value,
            "order_type": order.order_type.value,
            "quantity": order.quantity,
            "price": order.price,
            "stop_price": order.stop_price
        }

        logger.info(
            f"Order Request: {request_log}"
        )

        if order.order_type == OrderType.MARKET:

            response = self.client.place_market_order(
                symbol=order.symbol,
                side=order.side.value,
                quantity=order.quantity
            )

        elif order.order_type == OrderType.LIMIT:

            response = self.client.place_limit_order(
                symbol=order.symbol,
                side=order.side.value,
                quantity=order.quantity,
                price=order.price
            )

        elif order.order_type == OrderType.STOP_LIMIT:

            response = self.client.place_stop_limit_order(
                symbol=order.symbol,
                side=order.side.value,
                quantity=order.quantity,
                price=order.price,
                stop_price=order.stop_price
            )

        else:
            raise ValidationError(
                f"Unsupported order type: "
                f"{order.order_type}"
            )

        logger.info(
            f"Order Response: {response}"
        )

        order_status = (
            self.client.get_order_status(
                symbol=order.symbol,
                order_id=response["orderId"]
            )
        )

        logger.info(
            f"Final Order Status: "
            f"{order_status}"
        )

        return order_status


def summarize_response(
    response: dict
):

    return {
        "order_id": response.get("orderId"),
        "status": response.get("status"),
        "symbol": response.get("symbol"),
        "side": response.get("side"),
        "type": response.get("type"),
        "executed_qty": response.get("executedQty"),
        "avg_price": response.get("avgPrice")
    }


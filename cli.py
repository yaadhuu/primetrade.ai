import typer

from bot.models import (
    OrderRequest,
    OrderSide,
    OrderType
)

from bot.orders import (
    OrderService,
    summarize_response
)

from bot.exceptions import (
    ValidationError,
    BinanceClientError
)

app = typer.Typer()


@app.command()
def place_order(
    symbol: str = typer.Option(
        ...,
        "--symbol"
    ),
    side: str = typer.Option(
        ...,
        "--side"
    ),
    order_type: str = typer.Option(
        ...,
        "--order-type"
    ),
    quantity: float = typer.Option(
        ...,
        "--quantity"
    ),
    price: float = typer.Option(
        None,
        "--price"
    ),
    stop_price: float = typer.Option(
        None,
        "--stop-price"
    )
):

    try:

        order = OrderRequest(
            symbol=symbol.upper(),
            side=OrderSide(
                side.upper()
            ),
            order_type=OrderType(
                order_type.upper()
            ),
            quantity=quantity,
            price=price,
            stop_price=stop_price
        )

        service = OrderService()

        response = service.place_order(
            order
        )

        summary = summarize_response(
            response
        )

        typer.echo("\nOrder Request")
        typer.echo("-" * 40)

        typer.echo(
            f"Symbol: {order.symbol}"
        )
        typer.echo(
            f"Side: {order.side.value}"
        )
        typer.echo(
            f"Type: {order.order_type.value}"
        )
        typer.echo(
            f"Quantity: {order.quantity}"
        )

        if order.price:
            typer.echo(
                f"Price: {order.price}"
            )

        if order.stop_price:
            typer.echo(
                f"Stop Price: {order.stop_price}"
            )

        typer.echo("\nOrder Response")
        typer.echo("-" * 40)

        for key, value in summary.items():
            typer.echo(
                f"{key}: {value}"
            )

        typer.echo(
            "\n Order placed successfully"
        )

    except ValidationError as e:

        typer.echo(
            f"\n Validation Error: {e}"
        )

    except BinanceClientError as e:

        typer.echo(
            f"\n Binance API Error: {e}"
        )

    except Exception as e:

        typer.echo(
            f"\n Unexpected Error: {e}"
        )


if __name__ == "__main__":
    app()


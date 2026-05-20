from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from bot.client import BinanceClientError, get_client
from bot.logging_config import setup_logging
from bot.orders import OrderError, place_order
from bot.validators import ValidationError, validate_order_params

app = typer.Typer(
    name="trading-bot",
    help="Place orders on the Binance Futures Testnet via CLI.",
    add_completion=False,
    invoke_without_command=True,
)
console = Console()


def _print_order_summary(params: dict) -> None:
    table = Table(title="Order Summary", show_header=True, header_style="bold cyan")
    table.add_column("Field", style="bold", width=16)
    table.add_column("Value", width=24)

    table.add_row("Symbol", params["symbol"])
    table.add_row("Side", params["side"])
    table.add_row("Type", params["type"])
    table.add_row("Quantity", str(params["quantity"]))
    if "price" in params:
        table.add_row("Price", str(params["price"]))

    console.print(table)


def _print_order_response(response: dict) -> None:
    result_table = Table(
        title="Order Response", show_header=True, header_style="bold green"
    )
    result_table.add_column("Field", style="bold", width=16)
    result_table.add_column("Value", width=36)

    result_table.add_row("Order ID", str(response.get("orderId", "N/A")))
    result_table.add_row("Status", str(response.get("status", "N/A")))
    result_table.add_row("Executed Qty", str(response.get("executedQty", "N/A")))
    result_table.add_row("Avg Price", str(response.get("avgPrice", "N/A")))

    console.print(result_table)


@app.callback(invoke_without_command=True)
def order(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading pair (e.g., BTCUSDT)"),
    side: str = typer.Option(..., "--side", "-S", help="Order side: BUY or SELL"),
    type: str = typer.Option(..., "--type", "-t", help="Order type: MARKET or LIMIT"),
    quantity: float = typer.Option(..., "--quantity", "-q", help="Order quantity"),
    price: Optional[float] = typer.Option(
        None, "--price", "-p", help="Order price (required for LIMIT orders)"
    ),
    debug: bool = typer.Option(False, "--debug", "-d", help="Enable debug mode with tracebacks"),
) -> None:
    setup_logging(debug=debug)

    try:
        validated = validate_order_params(
            symbol=symbol,
            side=side,
            order_type=type,
            quantity=quantity,
            price=price,
        )
    except ValidationError as exc:
        console.print(Panel(str(exc), title="[bold red]Validation Error[/]", border_style="red"))
        raise typer.Exit(code=1)

    _print_order_summary(validated)

    try:
        client = get_client()
        response = place_order(client, validated)
    except (BinanceClientError, OrderError) as exc:
        console.print(Panel(str(exc), title="[bold red]Order Failed[/]", border_style="red"))
        if debug:
            console.print_exception()
        raise typer.Exit(code=1)

    _print_order_response(response)
    console.print(
        Panel(
            Text("Order placed successfully!", style="bold green"),
            border_style="green",
        )
    )


if __name__ == "__main__":
    app()

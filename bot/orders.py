import logging
from typing import Any, Dict

from binance.client import Client
from binance.exceptions import BinanceAPIException

from bot.validators import ValidationError

logger = logging.getLogger(__name__)


class OrderError(Exception):
    pass


def _build_order_params(validated_params: dict) -> dict:
    params: Dict[str, Any] = {
        "symbol": validated_params["symbol"],
        "side": validated_params["side"],
        "type": validated_params["type"],
        "quantity": validated_params["quantity"],
    }

    if validated_params["type"] == "LIMIT":
        params["price"] = str(validated_params["price"])
        params["timeInForce"] = "GTC"

    return params


def place_order(client: Client, validated_params: dict) -> dict:
    order_params = _build_order_params(validated_params)
    logger.info("Placing order with params: %s", order_params)

    try:
        response = client.futures_create_order(**order_params)
        logger.info("Order response: %s", response)
        return response
    except BinanceAPIException as exc:
        logger.exception("Binance API error while placing order.")
        raise OrderError(f"Binance API error: {exc.message}") from exc
    except Exception as exc:
        logger.exception("Unexpected error while placing order.")
        raise OrderError(f"Failed to place order: {exc}") from exc

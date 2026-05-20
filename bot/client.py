import os
import logging

from binance.client import Client
from binance.exceptions import BinanceAPIException

logger = logging.getLogger(__name__)

TESTNET_BASE_URL = "https://testnet.binancefuture.com"


class BinanceClientError(Exception):
    pass


def get_client() -> Client:
    api_key = os.environ.get("BINANCE_TESTNET_API_KEY")
    api_secret = os.environ.get("BINANCE_TESTNET_API_SECRET")

    if not api_key or not api_secret:
        logger.error("Missing API credentials in environment variables.")
        raise BinanceClientError(
            "Binance testnet API credentials not found. "
            "Please set BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET "
            "environment variables."
        )

    logger.info("Initializing Binance Futures Testnet client.")
    try:
        client = Client(api_key, api_secret, testnet=True)
        client.FUTURES_URL = TESTNET_BASE_URL
        client.futures_account()
        logger.info("Client initialized and authenticated successfully.")
    except BinanceAPIException as exc:
        logger.exception("Binance API authentication failed.")
        raise BinanceClientError(
            f"Authentication failed: {exc.message}"
        ) from exc
    except Exception as exc:
        logger.exception("Unexpected error during client initialization.")
        raise BinanceClientError(
            f"Failed to initialize client: {exc}"
        ) from exc

    return client

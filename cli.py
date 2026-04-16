import argparse
import json
import logging
import sys

from bot.client import BinanceFuturesClient
from bot.logging_config import setup_logging
from bot.orders import place_order_and_format_response
from bot.validators import validate_inputs
from bot.exceptions import ValidationError, BinanceAPIError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair symbol, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument(
        "--order-type",
        required=True,
        choices=["MARKET", "LIMIT", "STOP"],
        help="Order type",
    )
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price for LIMIT/STOP orders")
    parser.add_argument("--stop-price", type=float, help="Stop price for STOP orders")
    parser.add_argument(
        "--time-in-force",
        default="GTC",
        choices=["GTC", "IOC", "FOK"],
        help="Time in force for LIMIT/STOP orders",
    )
    return parser


def main() -> int:
    setup_logging()
    logger = logging.getLogger(__name__)
    parser = build_parser()
    args = parser.parse_args()

    try:
        validated = validate_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price,
            time_in_force=args.time_in_force,
        )

        print("\n=== Order Request Summary ===")
        print(json.dumps(validated, indent=2))

        client = BinanceFuturesClient()
        response = place_order_and_format_response(client, validated)

        print("\n=== Order Response Details ===")
        print(json.dumps(response, indent=2))
        print("\nSUCCESS: Order placed successfully.")
        return 0

    except ValidationError as exc:
        logger.exception("Validation error")
        print(f"\nFAILED: Validation error: {exc}")
        return 1
    except BinanceAPIError as exc:
        logger.exception("Binance API error")
        print(f"\nFAILED: Binance API error: {exc}")
        return 1
    except Exception as exc:
        logger.exception("Unexpected error")
        print(f"\nFAILED: Unexpected error: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

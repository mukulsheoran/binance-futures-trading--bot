import argparse
import logging

from bot.client import BinanceClient
from bot.orders import OrderService
from bot.validators import *
from bot.logging_config import setup_logging


def main():
    setup_logging()

    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    try:
        side = validate_side(args.side.upper())
        order_type = validate_order_type(args.type.upper())
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print("\nOrder Details:")
        print(args.symbol, side, order_type, quantity, price)

        client = BinanceClient().get_client()
        service = OrderService(client)

        response = service.place_order(
            args.symbol, side, order_type, quantity, price
        )

        print("\n SUCCESS")
        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))

    except Exception as e:
        print("\n ERROR:", e)
        logging.error(e)


if __name__ == "__main__":
    main()
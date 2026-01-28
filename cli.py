import argparse
import logging
from bot.client import BinanceFuturesClient
from bot.orders import place_market_order, place_limit_order, place_stop_limit_order
from bot.logging_config import setup_logger

def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("symbol")
    parser.add_argument("side")
    parser.add_argument("type")
    parser.add_argument("quantity", type=float)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)

    args = parser.parse_args()

    api_key = "1NKFyZiYmMZkjZuHpCs4y4hWPav5Xft3C12jQG32EBZFhbkqVQmhVprq7W8UqF2i"
    api_secret = "2DT2gh2mxWCJw4j1y7TyFisUJkz6EC37uUoLTy6zlouCUCrmK4xn8eXp9RSWy3Lp"

    client = BinanceFuturesClient(api_key, api_secret)

    try:
        if args.type == "MARKET":
            result = place_market_order(client, args.symbol, args.side, args.quantity)
        elif args.type == "LIMIT":
            result = place_limit_order(client, args.symbol, args.side, args.quantity, args.price)
        elif args.type == "STOP":
            result = place_stop_limit_order(
                client, args.symbol, args.side, args.quantity, args.price, args.stop_price
            )
        else:
            raise ValueError("Unsupported order type")

        print("Order placed successfully")
        print("Order ID:", result.get("orderId"))
        print("Status:", result.get("status"))
        print("Executed Qty:", result.get("executedQty"))
        print("Avg Price:", result.get("avgPrice", "N/A"))

    except Exception as e:
        logging.error(e)
        print("Order failed:", e)

if __name__ == "__main__":
    main()

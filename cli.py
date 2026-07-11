import sys
from bot.client import get_client
from bot.orders import place_order

def main():
    if len(sys.argv) < 4:
        print("Usage: python cli.py BUY BTCUSDT 0.001")
        return

    side = sys.argv[1].upper()
    symbol = sys.argv[2].upper()
    quantity = float(sys.argv[3])

    client = get_client()

    place_order(
        client=client,
        symbol=symbol,
        side=side,
        order_type="MARKET",
        quantity=quantity
    )

if __name__ == "__main__":
    main()
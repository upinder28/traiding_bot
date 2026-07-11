import logging
logging.basicConfig(
    filename="logs/trading_bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Order Request: {symbol} {side} {order_type} {quantity}")

        if order_type == "MARKET":
            order = client.new_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        else:
            order = client.new_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        print("\n✅ SUCCESS")
        print("Order ID:", order['orderId'])
        print("Status:", order['status'])
        print("Executed Qty:", order['executedQty'])

        if "fills" in order:
            total = 0
            qty = 0

            for fill in order["fills"]:
                total += float(fill["price"]) * float(fill["qty"])
                qty += float(fill["qty"])

            avg_price = total / qty
            print("Avg Price:", avg_price)

        else:
            print("Avg Price: N/A")

        return order

    except Exception as e:
        print("❌ ERROR:", str(e))
        raise
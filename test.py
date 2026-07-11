from binance.client import Client

api_key = "PASTE_YOUR_KEY_HERE"
api_secret = "PASTE_YOUR_SECRET_HERE"

client = Client(api_key, api_secret, testnet=True)

print(client.get_account())
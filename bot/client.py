import os
from dotenv import load_dotenv
from binance.spot import Spot

load_dotenv()

def get_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise Exception("API Key or Secret missing")

    client = Spot(
        api_key=api_key,
        api_secret=api_secret,
        base_url="https://testnet.binance.vision"  # ✅ TESTNET
    )

    return client
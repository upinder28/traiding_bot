# Binance Futures Testnet Trading Bot

A simplified Python trading bot that places BUY and SELL orders on Binance Futures Testnet (USDT-M).

## Features

- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL sides
- CLI based user input
- Order execution details
- Average price calculation
- API request and response logging
- Error handling

## Tech Stack

- Python 3.x
- Binance Futures Testnet API
- python-binance library

## Project Structure
trading_bot/
│
├── bot/
│ ├── client.py
│ └── orders.py
│
├── logs/
│ └── trading_bot.log
│
├── cli.py
├── requirements.txt
└── README.md


## Setup Instructions

### 1. Clone Repository

```bash
git clone <repository-url>
cd trading_bot
Install Dependencies
pip install -r requirements.txt
Error Handling

The application handles:

Invalid user inputs
API errors
Network failures
Order placement exceptions
Assumptions
The application is developed for Binance Futures Testnet only.
API keys are required for authentication.
Orders are placed using USDT-M Futures.
Author

Upinder Kaur"# binance-futures-trading-bot" 
# binance-futures-trading-bot
# traiding_bot

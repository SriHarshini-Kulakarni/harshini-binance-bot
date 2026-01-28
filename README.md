# Binance Futures Testnet Trading Bot

A CLI-based Python trading bot that places orders on Binance Futures Testnet (USDT-M).
The project follows a clean, reusable structure with proper input validation, logging, and error handling.

---

## Features

- Place Market and Limit orders on Binance Futures Testnet
- Supports both BUY and SELL
- Command-line interface (CLI)
- Input validation and exception handling
- Structured logging of API requests, responses, and errors
- Optional simple UI for demonstration (bonus)

---

## Requirements

- Python 3.x
- Binance Futures Testnet (USDT-M) account
- Binance Futures Testnet API Key and Secret

---

## Setup Steps

1. Create a Binance Futures Testnet account  
   https://testnet.binancefuture.com

2. Generate Futures Testnet API keys  
   - Go to API Management  
   - Create a new API key  
   - Enable Futures permission  
   - Do not restrict IP access

3. Clone the repository  
   git clone https://github.com/SriHarshini-Kulakarni/harshini-binance-bot.git  
   cd harshini-binance-bot

4. (Recommended) Create and activate a virtual environment  
   python -m venv venv  
   venv\Scripts\activate

5. Install dependencies  
   pip install -r requirements.txt

6. Add your Binance Futures Testnet API key and secret in cli.py  
   (and in UI files if you use the UI)

---

## How to Run (Examples)

Market Order  
python cli.py BTCUSDT BUY MARKET 0.01

Limit Order  
python cli.py BTCUSDT SELL LIMIT 0.01 --price 90000

Stop-Limit Order (Bonus)  
python cli.py BTCUSDT BUY STOP 0.01 --price 61000 --stop_price 60500

---

## Logging

All API requests, responses, and errors are logged to the file:  
bot.log

The log file includes:
- At least one Market order
- At least one Limit order
- API error handling with timestamps

This log file is included in the repository and also submitted separately as required.

---

## Optional UI (Bonus)

A simple web-based UI is provided for demonstration purposes.

To run the UI:  
python ui.py

Then open in a browser:  
http://127.0.0.1:5000/

---

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── ui.py
├── requirements.txt
├── README.md
├── bot.log

---

## Assumptions

- Orders are placed only on Binance Futures Testnet (USDT-M).
- Due to low liquidity on the testnet, orders may remain in NEW status.
- This project focuses on order placement, not trading strategies or profitability.
- API keys are provided by the user and are not hardcoded in the repository.

---

## Notes

- The virtual environment (venv) is intentionally excluded from the repository.
- Logs are provided as proof of successful order placement as required by the assignment.

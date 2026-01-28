Binance Futures Testnet Trading Bot

Setup:
1. Create Binance Futures Testnet account
2. Generate API keys
3. Install dependencies:
   pip install -r requirements.txt

Run Examples:

Market Order:
python cli.py BTCUSDT BUY MARKET 0.01

Limit Order:
python cli.py BTCUSDT SELL LIMIT 0.01 --price 90000

Stop-Limit Order (Bonus):
python cli.py BTCUSDT BUY STOP 0.01 --price 61000 --stop_price 60500

Logs:
All API requests, responses, and errors are stored in bot.log

Optional UI:
Run a simple web UI using:
python ui.py
Then open http://127.0.0.1:5000/

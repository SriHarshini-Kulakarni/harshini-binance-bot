from flask import Flask, render_template_string, request
from bot.client import BinanceFuturesClient
from bot.orders import place_market_order, place_limit_order
from bot.logging_config import setup_logger

app = Flask(__name__)
setup_logger()

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Trading Bot UI</title>
    <style>
        body { font-family: Arial; background:#f5f5f5; }
        .box { width:400px; margin:50px auto; background:white; padding:20px; border-radius:8px; }
        input, select, button { width:100%; padding:8px; margin:6px 0; }
        button { background:#2563eb; color:white; border:none; }
    </style>
</head>
<body>
<div class="box">
<h2>Binance Futures Testnet Bot</h2>
<form method="post">
    <input name="symbol" placeholder="BTCUSDT" required>
    <select name="side">
        <option>BUY</option>
        <option>SELL</option>
    </select>
    <select name="type">
        <option>MARKET</option>
        <option>LIMIT</option>
    </select>
    <input name="quantity" placeholder="0.01" required>
    <input name="price" placeholder="Price (LIMIT only)">
    <button type="submit">Place Order</button>
</form>
{% if result %}
<p><b>Result:</b> {{ result }}</p>
{% endif %}
</div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        api_key = "1NKFyZiYmMZkjZuHpCs4y4hWPav5Xft3C12jQG32EBZFhbkqVQmhVprq7W8UqF2i"
        api_secret = "2DT2gh2mxWCJw4j1y7TyFisUJkz6EC37uUoLTy6zlouCUCrmK4xn8eXp9RSWy3Lp"

        client = BinanceFuturesClient(api_key, api_secret)

        symbol = request.form['symbol']
        side = request.form['side']
        order_type = request.form['type']
        quantity = float(request.form['quantity'])
        price = request.form.get('price')

        try:
            if order_type == 'MARKET':
                result = place_market_order(client, symbol, side, quantity)
            else:
                result = place_limit_order(client, symbol, side, quantity, float(price))
        except Exception as e:
            result = str(e)

    return render_template_string(HTML, result=result)

if __name__ == '__main__':
    app.run(debug=True)

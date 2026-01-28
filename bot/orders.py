from .validators import validate_order

def place_market_order(client, symbol, side, quantity):
    validate_order(symbol, side, "MARKET", quantity, None)
    return client.create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )

def place_limit_order(client, symbol, side, quantity, price):
    validate_order(symbol, side, "LIMIT", quantity, price)
    return client.create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )

# BONUS: Stop-Limit
def place_stop_limit_order(client, symbol, side, quantity, price, stop_price):
    return client.create_order(
        symbol=symbol,
        side=side,
        type="STOP",
        quantity=quantity,
        price=price,
        stopPrice=stop_price,
        timeInForce="GTC"
    )

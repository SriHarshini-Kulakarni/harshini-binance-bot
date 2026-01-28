import streamlit as st
from bot.client import BinanceFuturesClient
from bot.orders import place_market_order, place_limit_order
from bot.logging_config import setup_logger

# Setup
setup_logger()
st.set_page_config(page_title="Binance Futures Trading Bot", layout="centered")

st.title("📈 Binance Futures Trading Bot (Testnet)")
st.caption("CLI-first trading bot with optional Streamlit UI")

# ----------- INPUTS -----------
symbol = st.text_input("Symbol", value="BTCUSDT")
side = st.selectbox("Side", ["BUY", "SELL"])
order_type = st.selectbox("Order Type", ["MARKET", "LIMIT"])
quantity = st.number_input(
    "Quantity",
    min_value=0.001,
    value=0.01,
    step=0.001
)

# ✅ Price only for LIMIT orders
price = None
if order_type == "LIMIT":
    price = st.number_input(
        "Price (Limit only)",
        min_value=1.0,
        value=80000.0,
        step=100.0
    )

# ----------- API KEYS -----------
api_key = "1NKFyZiYmMZkjZuHpCs4y4hWPav5Xft3C12jQG32EBZFhbkqVQmhVprq7W8UqF2i"
api_secret = "2DT2gh2mxWCJw4j1y7TyFisUJkz6EC37uUoLTy6zlouCUCrmK4xn8eXp9RSWy3Lp"

# ----------- PLACE ORDER -----------
if st.button("🚀 Place Order"):
    try:
        client = BinanceFuturesClient(api_key, api_secret)

        if order_type == "MARKET":
            result = place_market_order(
                client=client,
                symbol=symbol,
                side=side,
                quantity=quantity
            )

        elif order_type == "LIMIT":
            if price is None:
                st.error("Price is required for LIMIT orders")
                st.stop()

            result = place_limit_order(
                client=client,
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price
            )

        st.success("Order processed successfully!")

        # ✅ Neatly structured response
        st.subheader("Order Response")
        st.json(result)

    except Exception as e:
        st.error(f"Order failed: {e}")

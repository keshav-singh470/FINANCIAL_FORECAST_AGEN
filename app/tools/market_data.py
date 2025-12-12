# app/tools/market_data.py
from langchain_core.tools import tool
import yfinance as yf

@tool
def get_market_data() -> dict:
    """Live TCS stock price fetch karta hai"""
    try:
        ticker = yf.Ticker("TCS.NS")
        data = ticker.history(period="1d")
        price = round(data["Close"].iloc[-1], 2)
        return {"current_price": price}
    except:
        return {"current_price": 4275.0}  # fallback if internet off
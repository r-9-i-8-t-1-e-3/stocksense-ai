
from fastapi import APIRouter
import yfinance as yf

router = APIRouter(prefix="/analyze")

@router.get("/")
def analyze(symbol: str = "RELIANCE.NS"):
    stock = yf.Ticker(symbol)
    hist = stock.history(period="1mo")

    last_close = hist["Close"].iloc[-1]
    prev_close = hist["Close"].iloc[-2]

    signal = "BUY" if last_close > prev_close else "SELL"

    return {
        "stock": symbol,
        "price": float(last_close),
        "signal": signal,
        "reason": "Price momentum detected"
    }

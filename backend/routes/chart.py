
from fastapi import APIRouter
import yfinance as yf

router = APIRouter(prefix="/chart")

@router.get("/")
def get_chart(symbol: str = "RELIANCE.NS"):
    stock = yf.Ticker(symbol)
    hist = stock.history(period="1mo")
    return {
        "dates": list(hist.index.astype(str)),
        "prices": list(hist["Close"])
    }


from fastapi import FastAPI
from routes import analyze, portfolio, chart

app = FastAPI()

app.include_router(analyze.router)
app.include_router(portfolio.router)
app.include_router(chart.router)

@app.get("/")
def root():
    return {"msg": "StockSense AI PRO Running"}

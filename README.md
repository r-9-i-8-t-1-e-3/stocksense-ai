# StockSense AI – Intelligent Investor Copilot

## 🚀 Overview
StockSense AI is an AI-powered decision engine designed for Indian retail investors. It transforms raw market data into actionable BUY/SELL/HOLD signals using a multi-agent system.

---

## ❗ Problem
Retail investors rely on tips and lack tools to analyze:
- Market trends
- Technical charts
- Portfolio risk

---

## 💡 Solution
StockSense AI provides:
- Real-time stock signals
- Chart analysis
- Portfolio insights
- AI-based explanations

---

## 🧠 Architecture
Multi-agent system:
- Data Agent → Fetches stock data (Yahoo Finance)
- Signal Agent → Detects patterns
- Analysis Agent → Combines insights
- Decision Agent → Generates signals
- Explanation Agent → Converts to simple language

---

## ⚙️ Tech Stack
- Backend: FastAPI
- Frontend: React.js
- Data: Yahoo Finance API
- Charts: Chart.js

---

## ▶️ Setup Instructions

### Backend
```bash
cd backend
pip install fastapi uvicorn yfinance
uvicorn main:app --reload

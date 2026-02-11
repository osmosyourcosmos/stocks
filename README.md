# Wyckoff Watchlist Alerts

A small FastAPI app that receives TradingView alert webhooks, verifies the symbol belongs to your TradingView watchlist, and forwards only Wyckoff Detector trigger events:

- SC
- AR
- Spring
- SOS
- BC
- UT
- SOW

## How it works

1. Create a TradingView alert from your **Wyckoff Detector - Bidwhales** indicator and set webhook URL to:
   `http://<your-host>:8000/tradingview-webhook`
2. Include fields like symbol/ticker and a message containing one of the events above.
3. This app checks whether symbol is in your watchlist (or in fallback CSV symbols).
4. If event + watchlist checks pass, it forwards a message to your outgoing webhook.

## Environment variables

- `TRADINGVIEW_SESSIONID`: TradingView `sessionid` cookie (used to fetch watchlists).
- `TRADINGVIEW_WATCHLIST_NAME`: Exact watchlist name in TradingView.
- `TRADINGVIEW_WATCHLIST_SYMBOLS`: Optional CSV fallback list (e.g. `NASDAQ:AAPL,NYSE:TSLA`).
- `ALERT_WEBHOOK_URL`: Destination webhook URL that receives `{"text": "..."}`.

If you set `TRADINGVIEW_WATCHLIST_SYMBOLS`, the app uses that and skips TradingView API calls.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
uvicorn app.main:app --reload
```

Health check:

```bash
curl http://localhost:8000/health
```

Example webhook:

```bash
curl -X POST http://localhost:8000/tradingview-webhook \
  -H 'content-type: application/json' \
  -d '{
    "ticker": "NASDAQ:AAPL",
    "message": "Wyckoff Detector trigger: Spring"
  }'
```

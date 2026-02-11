from fastapi import FastAPI, HTTPException

from app.config import settings
from app.models import TradingViewWebhookPayload
from app.notifier import Notifier
from app.watchlist import WatchlistService, extract_trigger_event

app = FastAPI(title="Wyckoff Watchlist Alerts")

watchlist_service = WatchlistService(
    sessionid=settings.tradingview_sessionid,
    watchlist_name=settings.tradingview_watchlist_name,
    fallback_symbols_csv=settings.tradingview_watchlist_symbols,
)
notifier = Notifier(settings.alert_webhook_url)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/tradingview-webhook")
async def tradingview_webhook(payload: TradingViewWebhookPayload) -> dict[str, str | bool]:
    symbols = await watchlist_service.load_symbols()

    symbol = payload.normalized_symbol()
    if not symbol:
        raise HTTPException(status_code=400, detail="Missing symbol/ticker in payload")

    if symbols and symbol not in symbols:
        return {"accepted": False, "reason": "symbol_not_in_watchlist", "symbol": symbol}

    trigger = extract_trigger_event(payload.event, payload.alert_name, payload.message)
    if not trigger:
        return {"accepted": False, "reason": "no_wyckoff_trigger", "symbol": symbol}

    text = f"Wyckoff trigger {trigger} detected for {symbol}"
    await notifier.send(text)
    return {"accepted": True, "symbol": symbol, "trigger": trigger}

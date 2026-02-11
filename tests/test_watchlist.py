from app.watchlist import TRIGGER_EVENTS, WatchlistService, extract_trigger_event


def test_extract_trigger_event_finds_supported_signal() -> None:
    signal = extract_trigger_event("Wyckoff Detector", "event: spring")
    assert signal == "SPRING"


def test_extract_trigger_event_ignores_unknown_tokens() -> None:
    signal = extract_trigger_event("hello world")
    assert signal == ""


def test_watchlist_csv_fallback() -> None:
    service = WatchlistService("", "", "NASDAQ:AAPL,NYSE:TSLA")
    symbols = __import__("asyncio").run(service.load_symbols())
    assert symbols == {"NASDAQ:AAPL", "NYSE:TSLA"}


def test_supported_events_cover_requested_set() -> None:
    assert {"SC", "AR", "SPRING", "SOS", "BC", "UT", "SOW"}.issubset(TRIGGER_EVENTS)

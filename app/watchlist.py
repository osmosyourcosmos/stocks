from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import httpx

TRIGGER_EVENTS = {"SC", "AR", "SPRING", "SOS", "BC", "UT", "SOW"}


@dataclass
class WatchlistService:
    sessionid: str
    watchlist_name: str
    fallback_symbols_csv: str = ""

    async def load_symbols(self) -> set[str]:
        if self.fallback_symbols_csv.strip():
            return {
                chunk.strip().upper()
                for chunk in self.fallback_symbols_csv.split(",")
                if chunk.strip()
            }

        if not self.sessionid or not self.watchlist_name:
            return set()

        headers = {
            "cookie": f"sessionid={self.sessionid}",
            "user-agent": "wyckoff-watchlist-alerts/0.1",
        }

        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.get("https://www.tradingview.com/api/v1/watchlists/", headers=headers)
            response.raise_for_status()
            payload = response.json()

        for watchlist in payload.get("data", []):
            if watchlist.get("name", "").strip().lower() == self.watchlist_name.strip().lower():
                symbols = watchlist.get("symbols", [])
                return {self._normalize_symbol(item) for item in symbols if self._normalize_symbol(item)}

        return set()

    @staticmethod
    def _normalize_symbol(raw: dict | str) -> str:
        if isinstance(raw, dict):
            candidate = raw.get("symbol") or raw.get("s") or ""
        else:
            candidate = raw
        return str(candidate).strip().upper()


def extract_trigger_event(*candidates: Iterable[str] | str) -> str:
    tokens: list[str] = []
    for candidate in candidates:
        if candidate is None:
            continue
        if isinstance(candidate, str):
            tokens.extend(candidate.replace("|", " ").replace("-", " ").split())
        else:
            for item in candidate:
                tokens.extend(str(item).replace("|", " ").replace("-", " ").split())

    for token in tokens:
        normalized = token.strip().upper().rstrip(".,:;!")
        if normalized in TRIGGER_EVENTS:
            return normalized
    return ""

from pydantic import BaseModel, Field


class TradingViewWebhookPayload(BaseModel):
    ticker: str = Field(default="", description="Ticker symbol in TradingView payload")
    symbol: str = Field(default="", description="Alternative symbol field")
    exchange: str = Field(default="", description="Exchange field")
    message: str = Field(default="", description="Raw alert text")
    alert_name: str = Field(default="", alias="alertName")
    event: str = Field(default="", description="Optional explicit event field")

    def normalized_symbol(self) -> str:
        raw = self.symbol or self.ticker
        return raw.strip().upper()

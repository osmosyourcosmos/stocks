import httpx


class Notifier:
    def __init__(self, webhook_url: str) -> None:
        self.webhook_url = webhook_url

    async def send(self, text: str) -> None:
        if not self.webhook_url:
            return

        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.post(self.webhook_url, json={"text": text})
            response.raise_for_status()

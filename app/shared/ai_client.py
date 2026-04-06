class AIClient:
    """Single wrapper for external AI SDKs (placeholder)."""

    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key

    async def generate(self, prompt: str) -> str:
        # Replace with real SDK call
        return f"Echo: {prompt}"

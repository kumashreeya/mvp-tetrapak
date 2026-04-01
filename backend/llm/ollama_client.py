import httpx

from config import settings


async def chat(messages: list[dict], model: str | None = None) -> str:
    """Send a chat completion request to Ollama and return the assistant message."""
    model = model or settings.ollama_model
    url = f"{settings.ollama_base_url}/api/chat"

    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
    }

    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        return data["message"]["content"]

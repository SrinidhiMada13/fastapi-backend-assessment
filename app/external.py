import httpx
import os

BASE_URL = os.getenv("EXTERNAL_API_BASE")

async def fetch_article(post_id: int):
    async with httpx.AsyncClient(timeout=5) as client:
        response = await client.get(f"{BASE_URL}/posts/{post_id}")
        response.raise_for_status()
        return response.json()

def generate_summary(content: str) -> str:
    return content[:100] + "..."

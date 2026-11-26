
import os
from dotenv import load_dotenv
from upstash_redis import Redis

load_dotenv()

redis_url = os.getenv("UPSTASH_REDIS_REST_URL")
redis_token = os.getenv("UPSTASH_REDIS_REST_TOKEN")

if not redis_url or not redis_token:
    raise ValueError("Upstash REST credentials are missing from .env")

redis_client = Redis(
    url=redis_url,
    token=redis_token
)


def save_message(session_id: str, role: str, content: str):
    key = f"chat:{session_id}"

    redis_client.rpush(key, f"{role}|{content}")
    redis_client.ltrim(key, -20, -1)
    redis_client.expire(key, 86400)


def get_chat_history(session_id: str) -> list[dict]:
    key = f"chat:{session_id}"
    messages = redis_client.lrange(key, 0, -1)

    history = []

    for message in messages:
        role, content = message.split("|", 1)
        history.append({
            "role": role,
            "content": content
        })

    return history


def clear_chat_history(session_id: str):
    redis_client.delete(f"chat:{session_id}")


def test_redis_connection():
    return redis_client.ping()

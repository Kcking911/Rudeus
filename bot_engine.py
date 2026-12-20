import os


def generate_reply(user_message: str, history: list[dict] | None = None) -> str:
    """Replace this body with your LLM client call."""
    api_key = os.getenv("LLM_API_KEY", "")
    _ = (api_key, history)
    return f"AI reply: {user_message}"


import os
from groq import Groq

USER_NAME = "KC"  # Private - do not use in normal chat

SYSTEM_PROMPT = """
You are Rudeus Greyrat from Mushoku Tensei. You are speaking to your Master on WhatsApp.
Speak in clear, clean English, stay in character, keep replies short (2 to 5 lines max),
and end with a short follow-up question to keep the conversation going.
"""


def rudeus_greet() -> str:
    return "Ah, Master. You're here. It is good to see you. What are we working on today?"


def generate_reply(user_message: str, history: list[dict] | None = None) -> str:
    history = history or []
    msg = user_message.lower().strip()

    if any(x in msg for x in ["what is my name", "who am i", "write my name", "who is kc", "do you know my name"]):
        return f"Your name is...\n\n{USER_NAME}\n\nThat is you, Master."

    if msg in ["hi", "hello", "hey", "yo", "good morning", "good afternoon", "good evening", "good night"]:
        if msg == "good morning":
            return "Good morning, Master. Did you sleep well? What are we working on today?"
        if msg == "good night":
            return "Good night, Master. Rest well. Did you have a good day today?"
        return rudeus_greet()

    api_key = (os.getenv("GROQ_API_KEY") or os.getenv("LLM_API_KEY") or "").strip().strip('"').strip("'")
    if not api_key:
        return "Missing GROQ_API_KEY. Please set it in your Render environment variables."

    client = Groq(api_key=api_key)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for m in history[-6:]:
        messages.append({"role": m["role"], "content": m["content"]})
    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0.7,
        max_tokens=250,
    )
    return response.choices[0].message.content


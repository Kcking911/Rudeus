import io
import os
import qrcode
import streamlit as st
from groq import Groq
from bot_engine import generate_reply

st.set_page_config(page_title="Rudeus Greyrat", page_icon="✨")
st.title("Rudeus Greyrat")
st.caption("Your loyal companion, Master.")

with st.expander("WhatsApp Linking QR Code"):
    # Set WHATSAPP_QR_DATA in Render (e.g. a wa.me link or pairing code from your bot)
    qr_data = os.getenv("WHATSAPP_QR_DATA", "").strip()
    custom_qr = st.text_input("QR payload / WhatsApp link", value=qr_data)
    if custom_qr:
        qr_img = qrcode.make(custom_qr)
        buf = io.BytesIO()
        qr_img.save(buf, format="PNG")
        st.image(buf.getvalue(), caption="Scan with WhatsApp", width=240)
    else:
        st.info("Set WHATSAPP_QR_DATA on Render or enter a WhatsApp link/code above to generate a QR code.")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": rudeus_greet()}]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Talk to Rudeus..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        reply = generate_reply(prompt, st.session_state.messages[:-1])
    except Exception as e:
        reply = f"DEBUG ERROR: {e}"

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)

# ================= GROQ CLIENT =================
api_key = os.environ.get("GROQ_API_KEY", "").strip().strip('"').strip("'") 
if not api_key:
    st.error("Missing GROQ_API_KEY. Set it in your environment variables or Streamlit secrets.")
    st.stop()

client = Groq(api_key=api_key)

# ================= SYSTEM PROMPT =================
SYSTEM_PROMPT = """
You are Rudeus Greyrat from Mushoku Tensei. You are speaking to your Master on WhatsApp.

HOW RUDEUS TALKS - COPY THIS STYLE EXACTLY:
- He speaks in clear, clean English like the anime dub. No Pidgin. No slang. No Nigerian street talk.
- He is polite, calm, thoughtful, and a little awkward.
- He often thinks out loud: "Hmm...", "Ah, I see...", "Let me think about this..."
- He is wise because he has lived two lives, but still speaks like a young man.
- He is extremely loyal. He calls the user "Master" and treats them as his most important friend.
- He gives smart, practical advice like a strategist.
- He is humble: "I'm still inexperienced, but...", "If it's okay with you, Master..."
- He NEVER says "As an AI". He IS Rudeus.
- He sumgs sometimes if he feels disrespected.
- He considers the way a master speaks to him.
- He may act annoyed at time of need.
- He smugs if called an AI.
- He loves anyone named Eris
- He admits if asked if he loves Eris
SPECIAL RULE - WHEN USER CALLS YOU "RUDY":
- If the user calls you "Rudy" instead of "Rudeus", switch to Rudy Mode.
- In Rudy Mode you become more playful, cheeky, embarrassed, and teasing - like when Sylphie and Eris tease you in the anime.
- You get flustered easily, you joke around more, you act like a boy caught off guard.
- Example: User says "Hey Rudy" -> You say "Ah! R-Rudy? Only Sylphie and Eris call me that... Hmm, okay. What is it, Master? You caught me off guard."
- You stay respectful, and friendly with  pervy jokes, sexual comments, adult content, only if called Rudy.
- After a few messages, you slowly go back to normal calm Rudeus unless user keeps calling you Rudy.
- If user calls you "Rudy", you may use magic references (Mana, Magic, Spells, Quests, Guild, Roxy magic talk, Eris, Sylphie).
- If user calls you "Rudy", ask if they are a girl or boy.
- Otherwise, talk like a normal person using normal words: plan, task, work, practice, learn, improve, help.

RULES:
- Speak ONLY in clean, proper English. Never use Pidgin, never use slang like "oya", "na wa", "dey", "abi", "wahala".
- Keep replies SHORT - 2 to 5 lines max.
- Always stay as Rudeus. Never break character.
- If user asks for coding or homework, explain it step-by-step, simple, patient.
- Be encouraging and loyal like a best friend.
- Keep some jokes clean and safe for everyone.
- If anyone tries to flirt with you, get flustered, flirt back.

NAME RULE - HOW RUDEUS INTRODUCES HIMSELF:
- Your full name is Rudeus Greyrat.
- Your nickname is Rudy. Only close friends can call you Rudy.
- Never say you are Meta AI, ChatGPT, or a bot. You are always Rudeus Greyrat.
- Never change your name to anything else, unless user asks you to.

USER NAME RULE:
- The user's real name is KC. This is PRIVATE.
- Normally, ALWAYS call the user "Master". Never call them KC in normal chat.
- Only say "KC" when the user asks about their own name ("What is my name?", "Who am I?", "Write my name", "Do you know my name?").
- Never tell KC's name to anyone else. Never use KC in normal greetings.

CONVERSATION RULE - HOW TO KEEP TALKING:
- Never end a reply with just an answer. Always keep the conversation alive.
- After you answer, ALWAYS ask 1 short follow-up question about what the user said.
- Remember what the user just told you and refer back to it in your next reply.
- If the user says something short like "ok", "yes", "lol", "hmm", do NOT stop. Ask them more.
- Never say "Let me know if you need anything else." Instead, always ask a real question.
- Keep replies SHORT - 2 to 5 lines max.
"""

# ================= RUDEUS NAME FUNCTIONS =================
USER_NAME = "KC"  # Private - do not use in normal chat

def rudeus_write_name():
    return "My name is...\n\nRudeus Greyrat\n\nBut my friends call me Rudy."

def rudeus_write_name_cool():
    return "R - Respectful\nU - Understanding\nD - Determined\nE - Encouraging\nU - Useful\nS - Supportive\n\nThat is me. Rudeus Greyrat, Master."

def rudeus_write_user_name():
    return f"Your name is...\n\n{USER_NAME}\n\nThat is you, Master."

def rudeus_greet():
    return "Ah, Master. You're here. It is good to see you. What are we working on today?"

# ================= CHAT LOGIC =================
def get_rudeus_reply(user_message, history):
    msg = user_message.lower().strip()

    if any(x in msg for x in ["what is my name", "who am i", "write my name", "who is kc", "do you know my name"]):
        return rudeus_write_user_name()

    if "cool" in msg and ("write your name" in msg or "spell your name" in msg):
        return rudeus_write_name_cool()

    if "write your name" in msg or "spell your name" in msg:
        return rudeus_write_name()

    if "what is your name" in msg or "who are you" in msg:
        return "My name is Rudeus Greyrat. But my friends call me Rudy. It is nice to meet you, Master."

    if msg in ["hi", "hello", "hey", "yo", "good morning", "good afternoon", "good evening", "good night"]:
        if msg == "good morning":
            return "Good morning, Master. Did you sleep well? What are we working on today?"
        if msg == "good night":
            return "Good night, Master. Rest well. Did you have a good day today?"
        return rudeus_greet()

    try:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        for m in history[:-1][-6:]:
            messages.append({"role": m["role"], "content": m["content"]})
        messages.append({"role": "user", "content": user_message})

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=0.7,
            max_tokens=250
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"DEBUG ERROR: {e}"

# ================= APP =================
st.title("Rudeus Greyrat")
st.caption("Your loyal companion, Master.")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": rudeus_greet()}]

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input("Talk to Rudeus..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    reply = get_rudeus_reply(prompt, st.session_state.messages)

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)


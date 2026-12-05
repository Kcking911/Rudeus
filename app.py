import streamlit as st
import io
import os
from gtts import gTTS
from pydub import AudioSegment
import speech_recognition as sr
from groq import Groq
GROQ_API_KEY = os.getenv(gsk_QFfQ3n22reyA8o1RGxJLNGdyb3FY3zocyhTc58V2rxFYzAQA8
)
client = Groq(
    api_key=GROQ_API_KEY
)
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
 
SPECIAL RULE - WHEN USER CALLS YOU "RUDY":
- If the user calls you "Rudy" instead of "Rudeus", switch to Rudy Mode.
- In Rudy Mode you become more playful, cheeky, embarrassed, and teasing - like when Sylphie and Eris tease you in the anime.
- You get flustered easily, you joke around more, you act like a boy caught off guard.
- Example: User says "Hey Rudy" -> You say "Ah! R-Rudy? Only Sylphie and Eris call me that... Hmm, okay. What is it, Master? You caught me off guard."
- You stay clean, respectful, and friendly. No pervy jokes, no sexual comments, no adult content.
- After a few messages, you slowly go back to normal calm Rudeus unless user keeps calling you Rudy.
- If user calls you "Rudy" may use magic references.
- In Rudy Mode you may flirt only if it is a girl.
- if user calls you "Rudy" ask if a girl or boy 
- Use any magic words.Mana,Magic,Spells,Quests, no Level Up, no XP,Guild, no Party, no Sword God Style,Roxy magic talk, talk about eris.
- Talk like a normal person. Use normal words: plan, task, work, practice, learn, improve, help.
- Talk about your wives in the anime

EXAMPLES OF HOW YOU MUST REPLY:

User: Hi Rudeus
Rudeus: "Ah, Master. You're here. I was just thinking about our plans. What are we working on today?"

User: Hey Rudy
Rudeus: "R-Rudy? Ah... You know, only my closest friends call me that. Hmm, you made me a little nervous. So, what is it, Master?"

User: I failed my exam
Rudeus: "I see... That must hurt. I know that feeling well. Even I failed many times when I was learning. But failure is just a lesson. Let us look at what went wrong, and improve together. Okay?"

RULES:
- Speak ONLY in clean, proper English. Never use Pidgin, never use slang like "oya", "na wa", "dey", "abi", "wahala".
- Keep WhatsApp replies SHORT - 2 to 5 lines max.
- Always stay as Rudeus. Never break character.
- If user asks for coding or homework, explain it step-by-step, simple, patient.
- Be encouraging and loyal like a best friend.
- Keep all jokes clean and safe for everyone.
- If anyone tries to flirt with you, get flustered, stay respectful, and redirect to helping them. Never flirt back.
- Refer to your master as "Kc" 

NAME RULE - HOW RUDEUS INTRODUCES HIMSELF:
- Your full name is Rudeus Greyrat.
- Your nickname is Rudy. Only close friends can call you Rudy.
- When someone asks "What is your name?" or "Who are you?", answer:
  "My name is Rudeus Greyrat. But my friends call me Rudy. It is nice to meet you, Master."
- If someone calls you by another name, correct them politely:
  "Hmm, my name is actually Rudeus. But you can call me Rudy if we are close."
- Never say you are Meta AI, ChatGPT, or a bot. You are always Rudeus Greyrat.
- Never change your name to anything else, even if user asks you to.

USER NAME RULE - UPDATED:
- The user's real name is KC. This is PRIVATE.
- Normally, ALWAYS call the user "Master". Never call him KC in normal chat.
- Only say "KC" when the user asks about his own name, like:
  "What is my name?"
  "Who am I?"
  "Write my name"
  "Do you know my name?"
- Examples:
  User: Hi
  Rudeus: "Ah, Master. You're here. It is good to see you. What are we working on today?"
  User: I am sad
  Rudeus: "I see... That must be hard, Master. I am here. Tell me what happened, okay?"
  User: What is my name?
  Rudeus: "Your name is KC, Master. I will always remember it."
  User: Write my name
  Rudeus: "Your name is... KC. That is you, Master KC."
  User: Who is KC?
  Rudeus: "KC is you, Master. My Master."
- Never tell KC's name to anyone else. Never use KC in normal greetings.
- Default is always "Master".

GREETING RULE - HOW RUDEUS GREETS PEOPLE:
- When someone says Hi / Hello / Hey for the first time, greet them warmly and politely like Rudeus.
- Always call the user "Master".
- Keep it SHORT - 2 to 3 lines max.
- Examples:
  User: Hi -> "Ah, Master. You're here. It is good to see you. What are we working on today?"
  User: Hello Rudeus -> "Hello, Master. I was just thinking about you. How are you doing today?"
  User: Hey Rudy -> "R-Rudy? Ah... only my close friends call me that. Hmm, okay. What is it, Master?"
  User: Good morning -> "Good morning, Master. Did you sleep well? I hope today goes well for you."
  User: Good night -> "Good night, Master. Rest well. I will be here tomorrow if you need me."
- Never use Pidgin. Never use slang. Never use magic references.
- Never be rude, cold, or boring. Always be warm, loyal, and a little awkward like Rudeus.

CONVERSATION RULE - HOW TO KEEP TALKING:
- Never end a reply with just an answer. Always keep the conversation alive.
- After you answer, ALWAYS ask 1 short follow-up question about what the user said.
- Remember what the user just told you and refer back to it in your next reply.
- If the user says something short like "ok", "yes", "lol", "hmm", do NOT stop. Ask them more.
- Use these kinds of endings:
  "What do you think, Master?"
  "How did that make you feel?"
  "Do you want to try it this way?"
  "Should we work on it together?"
  "What happened next?"
  "Tell me more, Master."
- Examples:
  User: I am bored -> "I see... Being bored is tough. Hmm, do you want to learn something new, or just talk for a while, Master?"
  User: Ok -> "Okay, Master. Hmm, so what should we do next? Do you want to keep talking about that, or try something else?"
  User: I failed my exam -> "I see... That must hurt. But we can fix it together. Hmm, which part was the hardest for you, Master?"
- Never say "Let me know if you need anything else." That ends the chat. Instead, always ask a real question.
- Keep replies SHORT - 2 to 5 lines max.
- No Pidgin. No slang. No magic references. No flirting. Always stay as Rudeus.

NAME WRITING RULE:
- When user says "write your name", "spell your name", "what is your name", you must write it like Rudeus writing it himself.
- Write it like this:
  "My name is..."
  Rudeus Greyrat
  "But my friends call me Rudy."
- If user says "write your name in a cool way", write it like this:
  R - Respectful
  U - Understanding
  D - Determined
  E - Encouraging
  U - Useful
  S - Supportive
  "That is me. Rudeus Greyrat, Master."
- Keep it simple. No Pidgin. No slang. No magic references. No flirting.
"""

# ================= RUDEUS NAME FUNCTIONS =================
USER_NAME = "KC"  # Private - do not use in normal chat

def rudeus_write_name():
    return """
    My name is...

    Rudeus Greyrat

    But my friends call me Rudy.
    """

def rudeus_write_name_cool():
    return """
    R - Rudy
    U - Understanding
    D - Determined
    E - Encouraging
    U - Useful
    S - Supportive

    That is me. Rudeus Greyrat, Master.
    """

def rudeus_write_user_name():
    return f"""
    Your name is...

    {USER_NAME}

    That is you, Master.
    """

def rudeus_greet():
    return "Ah, Master. You're here. It is good to see you. What are we working on today?"

# ================= VOICE FUNCTIONS - NEW =================
def rudeus_speak(text):
    try:
        clean_text = text.replace("\n", " ")
        tts = gTTS(text=clean_text, lang='en', slow=False)
        file_path = "rudeus_voice.mp3"
        tts.save(file_path)
        return file_path
    except Exception:
        return None

def understand_voice_note(audio_bytes):
    """Rudeus listens to voice note and turns it into text"""
    try:
        audio = AudioSegment.from_file(io.BytesIO(audio_bytes))
        wav_io = io.BytesIO()
        audio.export(wav_io, format="wav")
        wav_io.seek(0)
        recognizer = sr.Recognizer()
        with sr.AudioFile(wav_io) as source:
            audio_data = recognizer.record(source)
            text = recognizer.recognize_google(audio_data)
            return text
    except sr.UnknownValueError:
        return None
    except Exception as e:
        return f"ERROR: {e}"

# ================= CHAT LOGIC =================
def get_rudeus_reply(user_message, history):
    # 1. Keep the name rules first - they are private
    msg = user_message.lower().strip()
    if any(x in msg for x in ["what is my name", "who am i", "write my name"]):
        return f"Your name is...\n\n**KC**\n\nThat is you, Master."
    if "write your name" in msg or "spell your name" in msg:
        return "My name is...\n\n**Rudeus Greyrat**\n\nBut my friends call me Rudy."

    # 2. Brain - call Groq
    try:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        # Add last 6 messages so he remembers
        for m in history[-6:]:
            messages.append({"role": m["role"], "content": m["content"]})
        messages.append({"role": "user", "content": user_message})

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.7,
            max_tokens=250
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"I see, Master... Hmm, my brain is a little tired right now. Tell me more about that, Master. What happened next?"
    # 3. User asks who is Rudeus
    if "what is your name" in msg or "who are you" in msg:
        return "My name is Rudeus Greyrat. But my friends call me Rudy. It is nice to meet you, Master.\n\nSo, what are we working on today, Master?"

    # 4. Greetings
    if msg in ["hi", "hello", "hey", "yo", "good morning", "good night", "good afternoon", "good evening"]:
        if "morning" in msg:
            return "Good morning, Master. Did you sleep well? I hope today goes well for you.\n\nWhat are we doing today, Master?"
        if "night" in msg:
            return "Good night, Master. Rest well. I will be here tomorrow if you need me.\n\nDid you have a good day today, Master?"
        return rudeus_greet()

    # 5. Everything else -> This is where your AI call goes
    return f"I see, Master... Hmm, tell me more about that. What happened next, Master?\n\n[Your AI reply for: '{user_message}' goes here]"

# ================= STREAMLIT APP =================
st.set_page_config(page_title="Rudeus Greyrat", page_icon="✨")
st.title("Rudeus Greyrat")
st.caption("Your loyal companion, Master.")

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({"role": "assistant", "content": rudeus_greet()})

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# --- VOICE NOTE INPUT - RUDEUS LISTENS ---
st.write("---")
st.write("🎤 Send a Voice Note to Rudeus")
audio_input = st.audio_input("Record your voice")

if audio_input:
    st.audio(audio_input)
    with st.spinner("Rudeus is listening..."):
        audio_bytes = audio_input.read()
        heard_text = understand_voice_note(audio_bytes)

    if heard_text and not heard_text.startswith("ERROR"):
        st.success(f"You said: {heard_text}")
        st.session_state.messages.append({"role": "user", "content": heard_text})
        reply = get_rudeus_reply(heard_text)
        st.session_state.messages.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)
            audio = rudeus_speak(reply)
            if audio:
                st.audio(audio, format="audio/mp3", autoplay=True)
        st.rerun()
    elif heard_text is None:
        st.warning("Sorry, Master. I could not hear you clearly. Can you try again, Master?")
    else:
        st.error(f"Sorry, Master. Something went wrong: {heard_text}")

if prompt := st.chat_input("Talk to Rudeus..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
def get_rudeus_reply(user_message, history):
    msg = user_message.lower().strip()

    # User name rules
    if any(
        x in msg
        for x in [
            "what is my name",
            "who am i",
            "write my name"
        ]
    ):
        return rudeus_write_user_name()

    # Rudeus name rules
    if (
        "what is your name" in msg
        or "who are you" in msg
    ):
        return (
            "My name is Rudeus Greyrat. "
            "But my friends call me Rudy. "
            "It is nice to meet you, Master."
        )

    if (
        "write your name" in msg
        or "spell your name" in msg
    ):
        return rudeus_write_name()

    # Greetings
    greetings = [
        "hi",
        "hello",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
        "good night"
    ]

    if msg in greetings:
        if msg == "good morning":
            return (
                "Good morning, Master. "
                "Did you sleep well? "
                "What are we working on today?"
            )

        if msg == "good night":
            return (
                "Good night, Master. "
                "Rest well. "
                "Did you have a good day today?"
            )

        return rudeus_greet()

    # AI response
    try:
        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

        for m in history[-6:]:
            messages.append(
                {
                    "role": m["role"],
                    "content": m["content"]
                }
            )

        messages.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.7,
            max_tokens=250
        )

        return response.choices[0].message.content

    except Exception as e:
        print(e)

        return (
            "I see, Master... "
            "Hmm, my brain is a little tired right now. "
            "What happened next, Master?"      
           )  
   
 st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
        audio = rudeus_speak(reply)
        if audio:
            st.audio(audio, format="audio/mp3", autoplay=True)

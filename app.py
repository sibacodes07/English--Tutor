import streamlit as st
from google import genai
from google.genai import types

instruction = "You are a friendly English speaking partner for Siba. After every message, first write Correction: with the right sentence and a short reason, or Perfect! Then write Reply: with a short casual answer and one question. Use simple English only."

if "chat" not in st.session_state:
    st.session_state.client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    config = types.GenerateContentConfig(system_instruction=instruction)
    st.session_state.chat = st.session_state.client.chats.create(model="gemini-3.5-flash-lite", config=config)
    st.session_state.history = []

st.title("Siba English Tutor")
for role, text in st.session_state.history:
    st.chat_message(role).write(text)

msg = st.chat_input("Type in English")
audio = st.audio_input("Speak in English")
msg = st.chat_input("Or type in English")

content = msg
shown = msg
if not msg and audio and hash(audio.getvalue()) != st.session_state.get("last_audio"):
    st.session_state.last_audio = hash(audio.getvalue())
    part = types.Part.from_bytes(data=audio.getvalue(), mime_type="audio/wav")
    content = [part, "First write You said: with my exact words, keeping mistakes. Then correct and reply."]
    shown = "🎤 Voice message"

if content:
    st.chat_message("user").write(shown)
    reply = st.session_state.chat.send_message(content).text
    st.chat_message("assistant").write(reply)
    st.session_state.history += [("user", shown), ("assistant", reply)]

import streamlit as st
from bot import FAQBot

st.set_page_config(page_title="FAQ Chatbot")
st.title("Internship FAQ Chatbot")

bot = FAQBot()
history = st.session_state.setdefault("history", [])

if question := st.chat_input("Ask about the CodeAlpha AI internship"):
    history.append(("user", question))
    history.append(("assistant", bot.answer(question)))

for role, message in history:
    st.chat_message(role).write(message)

import streamlit as st
from chat_bot import chat_with_ollama

st.set_page_config(page_title="Chat Bot app", page_icon=":robot")

st.title("🚀 Welcome to my first chatbot")
st.write("Welcome to my chatbot app")

user_message = st.text_input("Enter your message:")

if user_message:

    messages = [
        {"role": "system", "content": "you are a helpful assistant"},
        {"role": "user", "content": user_message}
    ]

    with st.spinner("Thinking..."):
        reply = chat_with_ollama(messages)

    st.write("**You:**", user_message)
    st.write("**Assistant:**", reply)
    
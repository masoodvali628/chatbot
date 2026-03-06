import streamlit as st
from chat_bot import create_chat_chain, chat_with_memory

st.set_page_config(page_title="Chat Bot app", page_icon="🤖")

st.title("🤖 Masood's AI Chatbot")
st.subheader("Welcome 👋")
st.write("This chatbot is powered by Ollama and LangChain.")

# Initialize chat chain
if "chat_chain" not in st.session_state:
    st.session_state.chat_chain = create_chat_chain()
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    role = "user" if msg["role"] == "user" else "assistant"
    st.chat_message(role).write(msg["content"])

user_message = st.chat_input("Enter your message:")

# Function to highlight user words
def highlight_text(reply, user_input):
    words = reply.split()
    highlighted = ""

    for word in words:
        if word.lower() == user_input.lower():
            highlighted += f" **:orange[{word.upper()}]** "
        else:
            highlighted += f" {word} "

    return highlighted

if user_message:
    # Show user message
    st.chat_message("user").write(user_message)
    st.session_state.messages.append({"role": "user", "content": user_message})

    with st.spinner("ANALIZING..."):
        reply = chat_with_memory(st.session_state.chat_chain, user_message)

    # Highlight keyword
    highlighted_reply = highlight_text(reply, user_message)

    # Show assistant reply
    st.chat_message("assistant").markdown(highlighted_reply)

    st.session_state.messages.append({
        "role": "assistant",
        "content": highlighted_reply
    })
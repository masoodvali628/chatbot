import requests
import json
import pyttsx3

from langchain_community.llms import Ollama
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.chains import ConversationChain

MODEL_NAME = "llama3:latest"
OLLAMA_URL = "http://localhost:11434/api/chat"

# Initialize Text-to-Speech engine
engine = pyttsx3.init()
engine.setProperty("rate", 150)
import time

def speak(text):
    words = text.split()

    for word in words:
        print(f"\033[93m{word}\033[0m", end=" ", flush=True)
        time.sleep(0.2)

    print()

    engine.say(text)
    engine.runAndWait()


def create_chat_chain():
    llm = Ollama(model=MODEL_NAME, base_url="http://localhost:11434")
    memory = ConversationBufferMemory()
    chain = ConversationChain(llm=llm, memory=memory)
    return chain


def chat_with_memory(chain, user_input):
    result = chain.invoke({"input": user_input})
    return result["response"] if "response" in result else result["text"]


def main():
    print("🤖 Voice ChatBot with Memory (type 'exit' to quit)\n")

    chain = create_chat_chain()

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye 👋")
            speak("Goodbye")
            break

        print("Bot:", end=" ")

        reply = chat_with_memory(chain, user_input)

        speak(reply)


if __name__ == "__main__":
    main()
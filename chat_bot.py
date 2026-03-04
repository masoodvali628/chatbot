import requests
import json

MODEL_NAME = "llama3:latest"
OLLAMA_URL = "http://localhost:11434/api/chat"


def chat_with_ollama(messages):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "messages": messages,
            "stream": True
        },
        stream=True
    )

    full_reply = ""

    for line in response.iter_lines():
        if line:
            decoded_line = json.loads(line.decode("utf-8"))

            if "message" in decoded_line:
                content = decoded_line["message"]["content"]
                print(content, end="", flush=True)
                full_reply += content

    print()
    return full_reply


def main():
    print("🤖 Terminal ChatBot (type 'exit' to quit)\n")

    messages = [
        {"role": "system", "content": "You are a helpful AI assistant."}
    ]

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye 👋")
            break

        messages.append({"role": "user", "content": user_input})

        print("Bot: ", end="", flush=True)
        reply = chat_with_ollama(messages)

        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
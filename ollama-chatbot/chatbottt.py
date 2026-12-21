import ollama

MODEL = "qwen-coder-best"
assistant_name = "Me"
SYSTEM = f"You are a helpful assistant named {assistant_name}. Keep your answer under 100 words."
MAX_TURNS = 10

history = [{"role": "system", "content": SYSTEM}]
print("Welcome to the chatbot! Type /reset to forget, /persona to change the assistant's name, and /bye to quit.")

while True:
    user = input("You: ").strip()
    if user == "/bye":
        print("Goodbye!")
        break
    if not user:
        continue
    if user == "/reset":
        history = [{"role": "system", "content": SYSTEM}]
        print("Chat history reset.")
        continue
    if user == "/persona":
        newname = input("Enter new name for the assistant: ").strip()
        if newname:
            assistant_name = newname
            SYSTEM = f"You are a helpful assistant named {assistant_name}. Keep your answer under 100 words."
            history = [{"role": "system", "content": SYSTEM}]
            print(f"Assistant name changed to {assistant_name}. Chat history reset.")
        else:
            print("Name cannot be empty.")
        continue

    history.append({"role": "user", "content": user})

    print(f"{assistant_name}: ", end="", flush=True)
    reply = ""
    try:
        for chunk in ollama.chat(model=MODEL, messages=history, stream=True):
            piece = chunk["message"]["content"]
            print(piece, end="", flush=True)
            reply += piece
    except Exception as e:
        print(f"\n[Error] {e}")
        history.pop()  # remove the message that failed
        continue
    print()

    history.append({"role": "assistant", "content": reply})
    history = history[:1] + history[1:][-MAX_TURNS * 2:]

# very basic rule-based chatbot using only basic Python

def reply(msg):
    msg = msg.strip().lower()
    if msg in ("hello", "hi", "hey"):
        return "Hi!"
    elif "how are you" in msg or msg in ("how are you", "how're you"):
        return "I'm fine, thanks!"
    elif msg in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."

def main():
    print("Chatbot: (type 'bye' to exit)")
    while True:
        user = input("You: ")
        if not user:
            continue
        response = reply(user)
        print("Chatbot:", response)
        if response == "Goodbye!":
            break

if __name__ == "__main__":
    main()
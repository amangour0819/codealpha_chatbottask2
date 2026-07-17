"""
Task 4: Basic Rule-Based Chatbot

Key concepts used: if-elif, functions, loops, input/output
"""


def get_response(user_input: str) -> str:
    """Return a predefined reply based on the user's input."""
    text = user_input.lower().strip()

    if text in ("hello", "hi", "hey"):
        return "Hi! How can I help you today?"

    elif text in ("how are you", "how are you?"):
        return "I'm fine, thanks! How about you?"

    elif text in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye! Take care."

    elif "name" in text:
        return "I'm a simple rule-based chatbot."

    elif "help" in text:
        return "You can say: hello, how are you, bye."

    elif text == "":
        return "Please type something."

    else:
        return "Sorry, I didn't understand that. Try 'help' to see what I can do."


def chat():
    """Run the chatbot loop until the user says bye/exit/quit."""
    print("Chatbot: Hi! I'm a rule-based chatbot. Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print(f"Chatbot: {response}")

        if user_input.lower().strip() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    chat()

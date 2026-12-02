def get_response(message):
    """Return a predefined response for a supported command."""
    message = message.lower().strip()

    if message in ("hello", "hi"):
        return "Hello! How can I help you?"
    elif message == "how are you":
        return "I'm doing well, thanks for asking!"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "I don't understand that command. Try 'hello', 'how are you', or 'bye'."


def chatbot():
    """Run the chatbot until the user enters 'bye'."""
    print("Chatbot: Hello! Type 'hello', 'how are you', or 'bye' to chat.")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print(f"Chatbot: {response}")

        if user_input.lower().strip() == "bye":
            break


if __name__ == "__main__":
    chatbot()
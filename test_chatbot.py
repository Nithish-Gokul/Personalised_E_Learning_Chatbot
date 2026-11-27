from src.chatbot import get_response


print("Personalized E-Learning Chatbot")
print("--------------------------------")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break

    response, intent, confidence = get_response(user_input)

    print("Bot:", response)
    print("Intent:", intent)
    print("Confidence:", round(confidence, 2))
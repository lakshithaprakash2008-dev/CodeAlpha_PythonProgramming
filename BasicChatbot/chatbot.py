def chatbot():
    print("===== WELCOME TO PYTHON CHATBOT =====")
    print("Type 'bye' to end the conversation.")
    while True:
        user_input = input("\nYou: ").lower().strip()
        if user_input == "hello" or user_input == "hi":
            print("Bot: Hi! How can I help you?")
        elif user_input == "how are you":
            print("Bot: I'm fine, thanks! How about you?")
        elif user_input == "what is your name":
            print("Bot: I'm Python Chatbot.")
        elif user_input == "good morning":
            print("Bot: Good morning! Have a nice day.")
        elif user_input == "thank you" or user_input == "thanks":
            print("Bot: You're welcome!")
        elif user_input == "bye":
            print("Bot: Goodbye! Have a great day!")
            break
        else:
            print("Bot: Sorry, I don't understand that.")
chatbot()
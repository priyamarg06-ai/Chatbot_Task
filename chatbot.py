# Simple Rule-Based Chatbot using if-else
# Created for Elevate Labs Python Internship Task 8

print("🤖 Hello! I'm your friendly chatbot.")
print("Type 'bye' to end the conversation.\n")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello there! How can I help you today?")
    elif "how are you" in user_input:
        print("Bot: I'm just a bunch of Python code, but I'm doing great! 😊")
    elif "your name" in user_input:
        print("Bot: I'm Chatty, your Python chatbot!")
    elif "weather" in user_input:
        print("Bot: I can't check the weather yet, but it looks sunny in Python land ☀️")
    elif "time" in user_input:
        print("Bot: Sorry, I don’t have a watch, but you can check your clock! 🕒")
    elif "bye" in user_input:
        print("Bot: Goodbye! Have a nice day 👋")
        break
    else:
        print("Bot: Sorry, I didn’t understand that. Can you try again?")

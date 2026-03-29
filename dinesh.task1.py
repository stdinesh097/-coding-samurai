# Advanced Rule-Based Chatbot

import datetime

def get_response(user_input):
    user_input = user_input.lower().strip()

    # Greetings
    if user_input in ["hi", "hello", "hey"]:
        return "Hello! 😊 How can I help you today?"

    # Asking name
    elif "your name" in user_input:
        return "I am your Python chatbot 🤖"

    # Asking bot feeling
    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking 😊"

    # Asking time
    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        return f"Current time is {current_time}"

    # Asking date
    elif "date" in user_input:
        today = datetime.date.today()
        return f"Today's date is {today}"

    # Asking day
    elif "day" in user_input:
        day = datetime.datetime.now().strftime("%A")
        return f"Today is {day}"

    # Simple math
    elif "add" in user_input:
        try:
            parts = user_input.split()
            num1 = int(parts[-2])
            num2 = int(parts[-1])
            return f"Answer is {num1 + num2}"
        except:
            return "Please give numbers like: add 5 10"

    # Motivation / quotes
    elif "motivate" in user_input or "quote" in user_input:
        return "🔥 Success comes from consistency, not excuses!"

    # Help
    elif "help" in user_input:
        return """I can help you with:
- Greetings (hi, hello)
- Time / Date / Day
- Simple addition (add 5 10)
- Motivation quotes
- General chat 😊"""

    # Exit
    elif user_input in ["bye", "exit", "quit"]:
        return "exit"

    # Default reply
    else:
        return "Sorry, I didn't understand that 🤔 Try 'help' to see what I can do."

# Main chatbot loop
def chatbot():
    print("🤖 Chatbot: Hello! Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)

        if response == "exit":
            print("🤖 Chatbot: Goodbye! Have a great day 😊")
            break

        print("🤖 Chatbot:", response)

# Run chatbot
chatbot()

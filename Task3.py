#Basic Chatbot — Task 4
import datetime
import re

def calculate(msg):
    # Extract the math expression after keywords
    for keyword in ["what is", "calculate", "compute", "solve"]:
        if keyword in msg:
            expression = msg.split(keyword, 1)[1].strip()
            # Allow only safe math characters
            if re.fullmatch(r'[\d\s\+\-\*\/\.\(\)]+', expression):
                try:
                    result = eval(expression)
                    return f"The answer is {result}"
                except:
                    return "Hmm, I couldn't calculate that. Try something like 'what is 10 + 5'."
    return "Hmm, I couldn't find a math expression. Try 'what is 10 + 5'."

def get_response(user_input, user_name):
    msg = user_input.lower().strip()

    if msg in ["hello", "hi", "hey", "howdy"]:
        return f"Hey {user_name}! How can I help you today 😊?"
    elif msg in ["good morning"]:
        return f"Good morning, {user_name}! Hope you have a great day!"
    elif msg in ["good night"]:
        return f"Good night, {user_name}! Sleep well!"

    elif msg in ["how are you", "how are you?", "how r u"]:
        return "I'm doing great, thanks for asking! How about you?"
    elif msg in ["i am fine", "i'm fine", "i'm good", "i am good", "good", "fine"]:
        return f"Glad to hear that, {user_name}! "
    elif msg in ["i am sad", "i'm sad", "not good", "not great", "bad"]:
        return f"Aw, I'm sorry to hear that {user_name}. I hope things get better soon!"
    elif msg in ["i am happy", "i'm happy", "great", "amazing", "wonderful"]:
        return f"That's awesome, {user_name}! Keep smiling!"

    elif msg in ["what is your name", "what's your name", "who are you"]:
        return "I'm Echo, your friendly chatbot! Nice to meet you!"
    elif msg in ["who made you", "who created you"]:
        return f"I was created by {user_name}'s awesome developer!"
    elif msg in ["what can you do", "help"]:
        return ("I can chat with you, tell jokes, solve math, and more!\n"
                "   Try: 'tell me a joke', 'what is 10 + 5', or just say hi!")

    # Jokes
    elif msg in ["tell me a joke", "say a joke", "joke"]:
        return ("Why do programmers prefer dark mode?\n"
                "   Because light attracts bugs!😂")
    elif msg in ["another joke", "one more joke", "more joke"]:
        return ("Why did the Python programmer wear glasses?\n"
                "   Because they couldn't C!😂")

    # Math calculator
    elif any(word in msg for word in ["what is", "calculate", "compute", "solve"]) and \
         re.search(r'\d', msg):
        return calculate(msg)

    # General knowledge
    elif msg in ["what is python", "tell me about python"]:
        return ("Python is a popular, easy-to-learn programming language\n"
                "   used for web development, data science, AI, and more!")
    elif msg in ["what is ai", "what is artificial intelligence"]:
        return "AI is the simulation of human intelligence in machines. Pretty cool, right?"
    elif msg in ["what time is it", "current time"]:
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {now}"
    elif msg in ["what is today", "today's date", "what is the date"]:
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        return f"Today is {today}"

    # Farewell
    elif msg in ["bye", "goodbye", "see you", "exit", "quit"]:
        return f"Goodbye, {user_name}! It was great chatting with you!"

    # Unknown
    else:
        return "I am sorry. I don't understand that yet! Try asking something else."


def show_chat_history(history):
    print("\n" + "=" * 50)
    print("          CHAT HISTORY")
    print("=" * 50)
    for speaker, message in history:
        print(f"  {speaker:<8}: {message}")
    print("=" * 50)


def main():
    print("=" * 50)
    print("       ECHO CHATBOT")
    print("=" * 50)
    print("  Type 'bye' to exit | Type 'history' to see chat log")
    print("   Try: 'what is 10 + 5' or 'calculate 3 * 4'")
    print("=" * 50)

    user_name = input("\nWhat's your name? ").strip()
    if not user_name:
        user_name = "Friend"

    print(f"\nEcho : Nice to meet you, {user_name}! I'm Echo. How can I help you?\n")

    history = []

    while True:
        user_input = input(f"{user_name:<8}: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "history":
            show_chat_history(history)
            continue

        response = get_response(user_input, user_name)
        print(f"\nEcho    : {response}\n")

        history.append((user_name, user_input))
        history.append(("Echo", response))

        if user_input.lower() in ["bye", "goodbye", "see you", "exit", "quit"]:
            show_chat_history(history)
            break


if __name__ == "__main__":
    main()
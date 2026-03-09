from colorama import Fore, Style
import datetime

memory = []

def greet():
    print(Fore.CYAN + "Hello! I'm your enhanced chatbot")
    print("You can ask me about:")
    print("- your mood")
    print("- weather")
    print("- news")
    print("- time")
    print("Type 'exit' anytime to leave.\n")


def mood_response(user_input):
    if any(word in user_input for word in ["happy","good","great"]):
        print(Fore.GREEN + "That's awesome! I'm glad you're feeling good!")
    elif any(word in user_input for word in ["sad","bad","tired","angry"]):
        print(Fore.YELLOW + "I'm sorry you're feeling that way. Want to talk about it?")
    else:
        print(Fore.WHITE + "Thanks for sharing how you feel.")


def weather():
    print(Fore.BLUE + "Weather today is sunny with a chance of code!")


def news():
    print(Fore.MAGENTA + "Breaking news: Students are building chatbots worldwide!")


def time():
    now = datetime.datetime.now()
    print(Fore.CYAN + "Current time:", now.strftime("%H:%M:%S"))


def remember(text):
    memory.append(text)


def chatbot():
    greet()

    while True:
        user_input = input(Fore.WHITE + "\nYou: ").lower()

        if user_input == "exit":
            print(Fore.RED + "Goodbye! Have a great day!")
            break

        remember(user_input)

        if "weather" in user_input:
            weather()

        elif "news" in user_input:
            news()

        elif "time" in user_input:
            time()

        elif any(word in user_input for word in ["happy","sad","good","bad","angry"]):
            mood_response(user_input)

        else:
            print(Fore.WHITE + "Hmm... I didn't understand that yet.")

chatbot()
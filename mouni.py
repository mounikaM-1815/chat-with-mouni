from datetime import datetime

name = ""

print("===================================")
print("      Welcome to Chat with Mouni")
print("===================================")
print("How can I help you?")
print("Type 'help' to see available commands.")

while True:

    user = input("User: ").lower()

    if user == "hi" or user == "hello":
        print("😊 Mouni: Hello! Nice to meet you.")

    elif "my name is" in user:
        name = user.replace("my name is", "").strip().title()
        print(f"Mouni: Nice to meet you, {name}!")

    elif user == "who am i":
        if name:
            print(f"Mouni: Your name is {name}.")
        else:
            print("Mouni: I don't know your name yet.")

    elif user == "what is your name":
        print("Mouni: My name is Mouni.")

    elif user == "how are you" or user == "how are you mouni":
        print("Mouni: I am fine, thank you. What about you?")

    elif user == "i am good":
        print("😄 Mouni: That's great to hear!")

    elif user == "i am happy":
        print("😄 Mouni: Wonderful! Keep smiling.")

    elif user == "i am sad":
        print("😊 Mouni: Every difficult day teaches us something. Stay strong!")

    elif user == "what can you do":
        print("Mouni: I can answer questions, show date/time, motivate you, play a game, and do calculations.")

    elif user == "who created you":
        print("Mouni: I was created as a Python chatbot project.")

    elif user == "what is python":
        print("Mouni: Python is a high-level and easy-to-learn programming language.")

    elif user == "who developed python":
        print("Mouni: Python was developed by Guido van Rossum.")

    elif user == "when was python created":
        print("Mouni: Python was first released in 1991.")

    elif user == "why is python popular":
        print("Mouni: Python is popular because it is simple, readable, and widely used.")

    elif user == "what can python do":
        print("Mouni: Python can be used for web development, AI, data science, automation, and more.")

    elif user == "what are variables":
        print("Mouni: Variables are used to store data values in Python.")

    elif user == "what is a list":
        print("Mouni: A list is a collection that stores multiple items in a single variable.")

    elif user == "what is a loop":
        print("Mouni: A loop is used to repeat a block of code multiple times.")

    elif user == "what is an if statement":
        print("Mouni: An if statement is used to make decisions in a program.")

    elif user == "what is a function":
        print("Mouni: A function is a reusable block of code that performs a specific task.")

    elif user == "what is your favorite color":
        print("Mouni: Blue is my favorite color!")

    elif user == "what is your hobby":
        print("Mouni: My hobby is chatting with users and helping them.")

    elif user == "where are you from":
        print("Mouni: I live inside a Python program!")

    elif user == "tell me a joke":
        print("😂 Mouni: Why did the computer go to the doctor? Because it had a virus!")

    elif user == "good morning":
        print("🌞 Mouni: Good morning! Have a wonderful day.")

    elif user == "good afternoon":
        print("Mouni: Good afternoon! Hope you're having a great day.")

    elif user == "good evening":
        print("Mouni: Good evening! How was your day?")

    elif user == "thank you":
        print("🙏 Mouni: You're welcome!")

    elif user == "date":
        print("📅 Mouni:", datetime.now().strftime("%d-%m-%Y"))

    elif user == "time":
        print("🕒 Mouni:", datetime.now().strftime("%I:%M:%S %p"))

    elif user == "today":
        now = datetime.now()
        print("📅 Date:", now.strftime("%d-%m-%Y"))
        print("🕒 Time:", now.strftime("%I:%M:%S %p"))

    elif user == "motivate me":
        print("💪 Mouni: Success comes from consistency, not perfection.")

    elif user == "calculator":
        try:
            num1 = float(input("Enter first number: "))
            op = input("Enter operator (+, -, *, /): ")
            num2 = float(input("Enter second number: "))

            if op == "+":
                print("Result:", num1 + num2)
            elif op == "-":
                print("Result:", num1 - num2)
            elif op == "*":
                print("Result:", num1 * num2)
            elif op == "/":
                print("Result:", num1 / num2)
            else:
                print("Invalid operator.")
        except:
            print("Please enter valid numbers.")

    elif user == "game":
        secret = 7
        guess = int(input("Guess a number between 1 and 10: "))

        if guess == secret:
            print("🎉 Correct! You win.")
        else:
            print("😅 Wrong guess. Better luck next time.")

    elif user == "help":
        print("""
Available Commands:
- hi
- my name is <your name>
- who am i
- date
- time
- today
- motivate me
- calculator
- game
- tell me a joke
- bye
""")

    elif user == "bye":
        print("👋 Mouni: Goodbye! Have a wonderful day.")
        break

    else:
        print("Mouni: Sorry, I didn't understand that. Type 'help' to see available commands.")
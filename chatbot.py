def chatbot():
    print("Hello! I'm your AI chatbot.")
    name = input("What's your name? ").strip()

    if not name:
        name = "Friend"

    print(f"Nice to meet you, {name}!")

    while True:
        user_input = input(f"{name}: ").lower()

        if any(word in user_input for word in ["hi", "Hello", "hey"]):
            print(f"Bot: Hello {name}! How are you today?")
        
        elif "how are you" in user_input:
            print("Bot: I'm doing great! Thanks for asking.")

        elif "my name" in user_input:
            print(f"Bot: Of course! Your name is {name}.")

        elif "happy" in user_input:
            print(f"Bot: That's wonderful to hear, {name}! Keep smilling.")

        elif any(word in user_input for word in ["sad", "died"]):
            print(f"Bot: I'm sorry to hear that, {name}. I'm here if you want to talk.")



        elif any(word in user_input for word in ["bye", "exit", "quit"]):
            print(f"Bot: Goodbye {name}! Have a great day.")
            break
        
        else:
            print("Bot: That's interesting! Tell me more.")

chatbot()
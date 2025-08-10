

def chatbot():
    print("Chatbot: Hello! I'm a simple chatbot. Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input in ["hi", "hello", "hey"]:
            print("Chatbot: Hello there! How can I help you?")
        
        elif "your name" in user_input:
            print("Chatbot: I'm Chatbot 1.0! Nice to meet you.")
        
        elif "how are you" in user_input:
            print("Chatbot: I'm just a bunch of code, but I'm functioning as expected!")
        
        elif "help" in user_input:
            print("Chatbot: Sure! I can chat with you and answer simple questions like time, date, or greetings.")
        
        elif "time" in user_input:
            from datetime import datetime
            print(f"Chatbot: The current time is {datetime.now().strftime('%H:%M:%S')}")
        
        elif "date" in user_input:
            from datetime import datetime
            print(f"Chatbot: Today's date is {datetime.now().strftime('%Y-%m-%d')}")
        
        elif "bye" in user_input:
            print("Chatbot: Goodbye! Have a great day!")
            break
        
        else:
            print("Chatbot: Sorry, I didn't understand that. Can you please rephrase?")


chatbot()
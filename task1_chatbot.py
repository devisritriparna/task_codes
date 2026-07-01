print("Simple Rule-based Chatbot")
while True:
    q=input("You: ").lower()
    if q=="bye": print("Bot: Goodbye!"); break
    elif "hello" in q: print("Bot: Hello!")
    elif "name" in q: print("Bot: I am AI Bot.")
    elif "help" in q: print("Bot: How can I help?")
    else: print("Bot: I don't understand.")
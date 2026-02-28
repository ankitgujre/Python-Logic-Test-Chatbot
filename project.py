print("Welcome to your chatbot")
print("You can ask me basic question, Type 'bye' to exit from the bot")

# chatbot memory creation [dictionary of responses]
responses = {  # <-- FIXED: Added the missing 'p' here
    "hello": "Hi welcome! How can I help you?",
    "how are you": "I am very fine.",
    "who are you": "I am a smart chatbot.", # <-- FIXED: Made all keys lowercase
    "motivate me": "Keep going! Every bug in your project makes you a better developer.",
    "happy": "Great to hear that!"
}

# method function to get response of chatbot
def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
            
    return "I am not able to tell that yet, I am still learning."

# Continuous loop for the chatbot
while True:
    # Take user input
    userinput = input("Please ask your question: ")
    
    # Check if user wants to exit
    if userinput.lower() == 'bye':
        print("Bot reply: Goodbye!")
        break # This stops the loop and ends the program
        
    reply = getResponseOfBot(userinput)
    print("Bot reply:", reply)
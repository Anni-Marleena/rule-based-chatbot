import re
import random
from datetime import datetime

class ChatBot:
    def __init__(self, name="RuleBot"):
        self.name = name 
        self.history = [] #chat history

    def answer(self, message):
        self.history.append(message) #save the chat message to history

        if re.search(r"\b(hi|hello|good morning)\b", message):
            greetings_list = ["Hi!", "Hello!"]
            return random.choice(greetings_list)

        if re.search(r"\bclock\b", message):
            return f"Clock is now {datetime.now().strftime('%H:%M')}."
        
        if re.search(r"\bthank you\b", message):
            return "You're welcome"
        
        if re.search(r"\bbye|exit|goodbye|quit\b", message):
            return "Goodbye!"
        
        else:
            error_list = ["I don't understand.", "Could you say it differently?"]
            return random.choice(error_list)

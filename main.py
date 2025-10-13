from chatbot_logic import ChatBot
import tkinter as tk
from tkinter import scrolledtext

rulebasedbot = ChatBot("AssistantBot")

def send_message():

    message = input_field.get()
    if not message.strip():
        return 0
    
    chat_window.insert(tk.END, "You: " + message + "\n")
    answer = rulebasedbot.answer(message)
    chat_window.insert(tk.END, "Chatbot: " + answer + "\n")
    input_field.delete(0, tk.END)

    if "exit" in message():
        window.after(1000, window.destroy)
    
#Create main window

window = tk.Tk()
window.title("Rule-based chatbot")

chat_window = scrolledtext.ScrolledText(window, wrap = tk.WORD, width=50, height=20, state='normal')
chat_window.pack(padx=10, pady=10)

input_field = tk.Entry(window, width=40)
input_field.pack(side=tk.LEFT, padx=(10,0), pady=10)

send_button = tk.Button(window, text="Send", command=send_message)
send_button.pack(side=tk.LEFT, padx=10, pady=10)

#Start chatbot
window.mainloop()

# if __name__ == "__main__":
#     main()

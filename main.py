from chatbot_logic import ChatBot #bring the clas from module

def main():
    rulebasedbot = ChatBot("AssistantBot")
    print("Chatbot is available. Type 'exit' to quit.")

    while True:
        text_input = input("You: ")
        answer = rulebasedbot.answer(text_input)
        print("Chatbot:", answer)

        if "exit" in text_input.lower():
            break

if __name__ == "__main__":
    main()
"""Rule-based chatbot.
How it decides: the input is lowercased and checked against each rule's
keyword pattern, in order. The first match wins. If nothing matches,
a fallback reply is used.
"""
import re
from datetime import datetime

# (pattern, reply). \b means "whole word", so "hi" does not match "this".
RULES = [
    (r"\b(hi|hello|hey)\b", "Hello! How can I help you?"),
    (r"\bhow are you\b", "I'm doing well, thank you for asking!"),
    (r"\b(your name|who are you)\b", "I am a simple rule-based chatbot."),
    (r"\b(help|what can you do)\b", "Ask me about AI, Python, the time or the date."),
    (r"\b(ai|artificial intelligence)\b", "AI is the field of making computers do tasks that need human-like intelligence."),
    (r"\bpython\b", "Python is a beginner-friendly programming language."),
    (r"\btime\b", "time"),
    (r"\b(date|today)\b", "date"),
    (r"\b(thanks|thank you)\b", "You're welcome!"),
]

def get_reply(text):
    text = text.lower()
    for pattern, reply in RULES:
        if re.search(pattern, text):
            if reply == "time":
                return datetime.now().strftime("The time is %I:%M %p.")
            if reply == "date":
                return datetime.now().strftime("Today is %d %B %Y.")
            return reply
    return "Sorry, I don't understand. Type 'help' to see what I can do."

def main():
    print("Chatbot ready. Type 'bye' to exit.")
    while True:
        user = input("You: ").strip()
        if re.search(r"\b(bye|exit|quit)\b", user.lower()):
            print("Bot: Goodbye!")
            break
        print("Bot:", get_reply(user))

if __name__ == "__main__":
    main()

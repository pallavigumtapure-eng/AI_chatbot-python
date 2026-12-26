# PyBot: Rule-Based Chatbot

A simple command-line chatbot written in Python 3 (AI/ML Project 01).

## Features

- Welcome message and greeting by name
- Predefined replies for greetings, common questions, thanks and goodbyes
- `if-elif-else` matching, with a fallback for unsupported input
- `while` loop with exit commands: `exit`, `quit`, `bye`, `goodbye`
- Ignores letter case, extra spaces and end punctuation

## How to run

```bash
python chatbot.py
```

## Sample conversation

```text
Welcome to PyBot!
What is your name? Asha
PyBot: Nice to meet you, Asha! Type 'exit' to stop.
Asha: HELLO
PyBot: Hello, Asha! How can I help you?
Asha: exit
PyBot: Goodbye, Asha! Have a nice day.
```

## Testing

```bash
python -m unittest -v
```

The tests cover valid inputs, different letter cases, blank inputs and unsupported questions.

## Project structure

```text
python-chatbot/
├── chatbot.py
├── test_chatbot.py
├── README.md
└── .gitignore
```

## Source code

```python
"""Rule-based chatbot (AI/ML Project 01)."""

EXIT_COMMANDS = ("exit", "quit", "bye", "goodbye")


def clean_input(message):
    """Lowercase the message and remove extra spaces and end punctuation."""
    return " ".join(message.lower().split()).strip("!?.,")


def get_response(message, name="friend"):
    """Return a predefined reply for the user's message."""
    text = clean_input(message)

    if text == "":
        return "Please type something."
    elif text in ("hi", "hello", "hey", "good morning", "good evening"):
        return f"Hello, {name}! How can I help you?"
    elif text == "how are you":
        return "I'm doing well, thank you for asking!"
    elif text in ("what is your name", "who are you"):
        return "I'm PyBot, a simple chatbot written in Python."
    elif text in ("what can you do", "help"):
        return "I can reply to greetings, common questions, thanks and goodbyes."
    elif text == "what is python":
        return "Python is a popular, easy-to-read programming language."
    elif text == "what is ai":
        return "AI means computers doing tasks that usually need human intelligence."
    elif text in ("thanks", "thank you"):
        return f"You're welcome, {name}!"
    elif text in EXIT_COMMANDS:
        return f"Goodbye, {name}! Have a nice day."
    else:
        return "Sorry, I don't understand that. Type 'help' to see what I can do."


def main():
    """Greet the user and chat until an exit command is entered."""
    print("Welcome to PyBot!")
    name = input("What is your name? ").strip() or "friend"
    print(f"PyBot: Nice to meet you, {name}! Type 'exit' to stop.")

    while True:
        message = input(f"{name}: ")
        print(f"PyBot: {get_response(message, name)}")
        if clean_input(message) in EXIT_COMMANDS:
            break


if __name__ == "__main__":
    main()
```

# Hingshabti Club Chatbot

A rule-based chatbot written in **C++17** using Regular Expressions (`<regex>`). It is designed to assist Hingshabti Club members and visitors by answering questions about the club's activities, intellectual games, events, and music quizzes in Armenian.

<p align="center">
  <img
    src="https://github.com/user-attachments/assets/458727ff-51dd-4a5e-bd57-ba433325f054"
    alt="Hingshabti Club Chatbot Preview"
    width="300"
  />
</p>

## Features

- Rule-based response system
- Regex-based message recognition using `std::wregex`
- Armenian language support
- UTF-8 to wide-string text conversion
- Text preprocessing and normalization
- Case-insensitive message matching through text normalization
- Interactive command-line interface
- Predefined responses for common questions
- Exit command support (`exit`, `quit`)

## Technologies

- **C++17**
- **Standard Template Library (STL)**
- `<regex>` – regular expression support
- `<string>` – string and wide-string handling
- `<cwctype>` – wide-character processing

## Project Structure

```text
HingshabtiChatbot/
├── include/
│   ├── Chatbot.h
│   ├── Rules.h
│   └── TextCleaner.h
│
├── src/
│   ├── main.cpp
│   ├── chatbot.cpp
│   ├── rules.cpp
│   └── textCleaner.cpp
│
├── .gitignore
└── README.md
```

### Source Files

| File | Description |
|---|---|
| `main.cpp` | Application entry point and command-line interaction. |
| `chatbot.cpp` | Handles message processing, rule matching, and response generation. |
| `rules.cpp` | Defines predefined regex patterns and corresponding responses. |
| `textCleaner.cpp` | Handles text preprocessing, UTF-8 conversion, and normalization. |

## Getting Started

### Prerequisites

- A C++ compiler supporting C++17 (GCC or Clang).
- A terminal or command-line environment.

### Build

Clone the repository:

```bash
git clone https://github.com/reemarkk/HingshabtiChatbot.git
cd HingshabtiChatbot
```

Compile the project:

```bash
g++ -std=c++17 -Iinclude src/main.cpp src/chatbot.cpp src/rules.cpp src/textCleaner.cpp -o chatbot
```

### Run

On Linux and macOS:

```bash
./chatbot
```

On Windows:

```bash
chatbot.exe
```

## Telegram Bot

The same C++ rules also answer questions on Telegram. A small Python script (`telegram_bot.py`) receives messages from Telegram, passes each one to the C++ bot running in **pipe mode**, and sends the reply back.

```text
Telegram  <->  telegram_bot.py  <->  chatbot_pipe (C++ rules)
```

`src/pipe_main.cpp` is a second entry point: it reads one question per line from standard input and prints only the answer, one line per question.

### 1. Create the bot

In Telegram, open **@BotFather**, send `/newbot`, and choose a name and a username ending in `bot`. BotFather gives you a **token**. Keep it secret: do not commit it or put it in any file.

### 2. Build the pipe mode

```bash
g++ -std=c++17 -Iinclude src/pipe_main.cpp src/Chatbot.cpp src/Rules.cpp src/TextCleaner.cpp -o chatbot_pipe
```

Quick check:

```bash
echo "Երբ են խաղերը" | ./chatbot_pipe
```

### 3. Run the Telegram bot

Requires Python 3 (no extra packages).

```bash
export TELEGRAM_TOKEN="your-token-from-botfather"
python3 telegram_bot.py
```

The bot answers while the script is running. Press `Ctrl+C` to stop it. Telegram's `/start` and `/help` commands are answered with the greeting and the help text.

After changing `Rules.cpp`, rebuild `chatbot_pipe` and restart the script.

## Usage

Run the application and type your questions in Armenian. The chatbot processes the input, matches it against predefined rules, and returns the corresponding response.

Example:

```text
=== Հինգշաբթի ակումբի օգնական ===

Դուք: Բարև
Բոտ: Բարև։ Ինչո՞վ կարող եմ օգնել։

Դուք: Ի՞նչ միջոցառումներ եք կազմակերպում։
Բոտ: ...

Դուք: exit
```

## How It Works

1. The chatbot receives a message from the user.
2. The input is preprocessed and normalized using `TextCleaner`.
3. The cleaned message is checked against predefined regular expression patterns.
4. The first matching rule determines the response.
5. If no rule matches, the chatbot returns a default response.
6. The conversation ends when the user enters `exit`, `quit`, or a predefined farewell message.

## Project Purpose

This project was developed for educational purposes in collaboration with the founders of **Hingshabti Club**.

It demonstrates the use of C++, regular expressions, string processing, and modular programming to build a simple Armenian-language rule-based chatbot.

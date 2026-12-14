"""Telegram bridge for the Hingshabti Club chatbot.

The C++ bot (chatbot_pipe) does all the thinking. This script only:
  1. asks Telegram for new messages (long polling with getUpdates),
  2. writes each message as one line to chatbot_pipe,
  3. reads one line back and sends it to the chat (sendMessage).

Run:
  export TELEGRAM_TOKEN="123456:ABC..."   # from @BotFather, never commit it
  python3 telegram_bot.py
"""

import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE_PATH = os.path.join(HERE, "chatbot_pipe")

# Telegram commands have no rule in Rules.cpp, so we turn them into
# questions the C++ bot already understands.
COMMANDS = {
    "/start": "բարև",
    "/help": "օգնություն",
}


# ---------- C++ bot ----------

def start_bot():
    """Start chatbot_pipe once; it keeps running and answers line by line."""
    return subprocess.Popen(
        [PIPE_PATH],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        bufsize=1,  # line buffered
    )


def ask_bot(bot, question):
    """Send one question, read one answer."""
    # A Telegram message can have several lines, but the pipe expects
    # exactly one line per question, so join them with spaces.
    question = " ".join(question.split())
    bot.stdin.write(question + "\n")
    bot.stdin.flush()
    answer = bot.stdout.readline()
    if not answer:  # the C++ program stopped
        raise RuntimeError("chatbot_pipe stopped")
    return answer.rstrip("\n")


# ---------- Telegram API ----------

def telegram(token, method, params, timeout=10):
    """Call a Telegram Bot API method and return its 'result'."""
    url = "https://api.telegram.org/bot{}/{}".format(token, method)
    data = urllib.parse.urlencode(params).encode("utf-8")
    with urllib.request.urlopen(url, data=data, timeout=timeout) as response:
        body = json.loads(response.read().decode("utf-8"))
    if not body.get("ok"):
        raise RuntimeError(body.get("description", "Telegram error"))
    return body["result"]


def main():
    token = os.environ.get("TELEGRAM_TOKEN")
    if not token:
        sys.exit('TELEGRAM_TOKEN is not set. Run: export TELEGRAM_TOKEN="..."')
    if not os.path.exists(PIPE_PATH):
        sys.exit("chatbot_pipe not found. Build it first (see README).")

    try:
        me = telegram(token, "getMe", {})
    except urllib.error.HTTPError as error:
        if error.code in (401, 404):
            sys.exit("Telegram rejected the token (HTTP {}). Copy the full token "
                     "from @BotFather into TELEGRAM_TOKEN.".format(error.code))
        raise
    print("Bot @{} is running. Press Ctrl+C to stop.".format(me["username"]))

    bot = start_bot()
    offset = 0  # id of the next update we want

    while True:
        try:
            # Wait up to 30 s for new messages (long polling).
            updates = telegram(
                token, "getUpdates",
                {"offset": offset, "timeout": 30}, timeout=40,
            )
        except (urllib.error.URLError, OSError, RuntimeError) as error:
            print("Network problem, retrying in 5 s:", error)
            time.sleep(5)
            continue

        for update in updates:
            offset = update["update_id"] + 1  # mark it as handled

            message = update.get("message")
            if not message or "text" not in message:
                continue  # stickers, photos, edits... ignore

            chat_id = message["chat"]["id"]
            text = message["text"]
            command = text.split()[0].split("@")[0].lower() if text.strip() else ""
            question = COMMANDS.get(command, text)

            try:
                answer = ask_bot(bot, question)
            except (RuntimeError, BrokenPipeError):
                print("chatbot_pipe stopped, restarting it")
                bot = start_bot()
                answer = ask_bot(bot, question)

            print("Q:", text)
            print("A:", answer)

            try:
                telegram(token, "sendMessage", {"chat_id": chat_id, "text": answer})
            except (urllib.error.URLError, OSError, RuntimeError) as error:
                print("Could not send the answer:", error)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped.")

#include <clocale>
#include <iostream>
#include <string>
#include "Chatbot.h"

// Pipe mode: reads one question per line, prints only the reply.
// Used by the Telegram bridge (Python) instead of main.cpp.

int main() {
    // 1. Locale for Armenian letters (same as main.cpp)
    if (!setlocale(LC_ALL, "en_US.UTF-8")) setlocale(LC_ALL, "C.UTF-8");

    // 2. One bot, reused for every message
    Chatbot bot;

    std::string line;
    // 3. Read lines until the input ends (Python closes the pipe)
    while (std::getline(std::cin, line)) {
        // 4. Only the reply, flushed right away so Python is not left waiting
        std::cout << bot.reply(line) << std::endl;
    }

    return 0;
}

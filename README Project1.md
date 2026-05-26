# 🤖 Project 1 — Rule-Based AI Chatbot

> **DecodeLabs Industrial Training Kit** | Batch 2026  
> Powered by [DecodeLabs](http://www.decodelabs.tech) · Greater Lucknow, India

---

## 📌 Overview

| Field          | Details                                                  |
|----------------|----------------------------------------------------------|
| **Project**    | Project 1 — Rule-Based AI Chatbot                        |
| **Goal**       | Build a chatbot that responds to predefined user inputs  |
| **Phase**      | Foundation — Control Flow & Logic                        |
| **Key Skills** | Control flow, decision-making logic, basic AI concepts   |
| **Algorithm**  | Dictionary-based O(1) intent matching                    |
| **Language**   | Python 3.8+                                              |

---

## 📁 File Structure

```
project1_chatbot/
│
└── decobot.py       # Main chatbot script — run this
```

---

## ⚙️ Setup & Installation

No external libraries needed. This project uses **pure Python only**.

```bash
# Make sure Python is installed
python --version

# Run the chatbot
python decobot.py
```

---

## 🚀 How to Run

```bash
python decobot.py
```

**Expected interaction:**

```
=======================================================
      DecoBot — Rule-Based AI Chatbot | DecodeLabs
=======================================================
  Type 'help' to see what I can answer.
  Type 'exit' or 'quit' to shut down.
=======================================================

You: hello
DecoBot: Hello! I'm DecoBot, your AI assistant at DecodeLabs. How can I help?

You: what is ai
DecoBot: AI is the simulation of human intelligence by machines using data, logic, and learning.

You: tell me a joke
DecoBot: Why do programmers prefer dark mode? Because light attracts bugs!

You: exit
DecoBot: Shutting down... Goodbye! 👋
=======================================================
```

---

## 🧠 How It Works — The Architecture

The chatbot follows the **IPO Model** (Input → Process → Output):

```
RAW INPUT  ("Hello", "HELLO", "  hello  ")
     ↓
SANITIZATION  →  .lower().strip()  →  "hello"
     ↓
PROCESS  →  dictionary.get("hello", fallback)  →  O(1) lookup
     ↓
OUTPUT  →  print response
     ↓
LOOP AGAIN  (while True)
```

### Why a Dictionary Instead of If-Elif?

| Approach            | Time Complexity | Maintainability     |
|---------------------|-----------------|---------------------|
| If-Elif Ladder      | O(n) — linear   | High technical debt ❌ |
| Dictionary `.get()` | O(1) — constant | Easy to extend ✅   |

The dictionary handles **lookup + fallback in a single atomic operation**:

```python
reply = responses.get(user_input, "I do not understand.")
```

This is the same architecture used in real-world AI guardrail systems like NVIDIA NeMo and Llama Guard.

---

## 📋 Project Requirements Checklist

| Requirement      | Description                                      | Status |
|------------------|--------------------------------------------------|--------|
| `INPUT LOOP`     | Continuous `while True` cycle                    | ✅     |
| `SANITIZATION`   | Handle case & whitespace `.lower().strip()`      | ✅     |
| `KNOWLEDGE BASE` | Dictionary with 5+ intents (17 included)         | ✅     |
| `FALLBACK`       | Default response for unknown inputs              | ✅     |
| `EXIT STRATEGY`  | Clean `break` on `exit` or `quit`                | ✅     |

---

## 📚 Supported Intents

| Category     | Input Keywords                                           | 
|--------------|----------------------------------------------------------|
| Greetings    | `hello`, `hi`, `hey`                                     |
| Farewells    | `bye`, `goodbye`                                         |
| Identity     | `who are you`, `what are you`, `what is your name`       |
| DecodeLabs   | `what is decodelabs`, `what is this project`             |
| AI & ML      | `what is ai`, `what is machine learning`                 |
| Help         | `help`, `what can you do`                                |
| Personality  | `how are you`, `tell me a joke`, `what is python`        |
| **Fallback** | Any unknown input → `"I don't understand that yet."`     |

---

## 🔧 How to Add New Intents

Just add a new key-value pair to the `knowledge_base` dictionary inside `decobot.py`:

```python
knowledge_base = {
    # existing intents ...
    "what is your favourite color": "I love the color of clean code — plain white!",
    "who created you":              "I was built by an AI intern at DecodeLabs.",
}
```

No restructuring needed. Add as many as you want — performance stays O(1).

---

## 💡 Key Concepts Used

**Control Flow** — `while True` keeps the bot alive until a kill command is received.

**Sanitization** — `.lower().strip()` ensures `"Hello"`, `"HELLO"`, and `"  hello  "` all match the same key.

**HashMap / Dictionary** — Python dictionaries use hashing internally, giving constant-time O(1) lookups regardless of size.

**Fallback** — `.get(key, default)` returns the default value when a key is not found, preventing crashes.

**Exit Strategy** — `break` cleanly terminates the `while True` loop when the user types `exit` or `quit`.

---

## 🏢 Organization

**DecodeLabs**  
📞 +91 89330 06408  
✉️ decodelabs.tech@gmail.com  
🌐 [www.decodelabs.tech](http://www.decodelabs.tech)  
📍 Greater Lucknow, India

---

*"Before you build systems that learn on their own, you must master the art of teaching a machine through explicit if-else instructions."*  
*— DecodeLabs, Project 1 Brief*

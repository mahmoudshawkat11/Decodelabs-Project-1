
def get_response(user_input: str, knowledge_base: dict) -> str:
    """
    Phase 2 - PROCESS: Intent Matching via O(1) dictionary lookup.
    Uses .get() as a single atomic operation: lookup + fallback.
    """
    return knowledge_base.get(user_input, "I don't understand that yet. Try asking something else!")


def sanitize_input(raw_input: str) -> str:
    """
    Phase 1 - INPUT & SANITIZATION: Normalize raw user input.
    Converts to lowercase and strips leading/trailing whitespace.
    """
    return raw_input.lower().strip()


def run_chatbot():
    """
    Main chatbot engine — The Heartbeat (Infinite Loop).
    Runs continuously until the kill command ('exit' or 'quit') is received.
    """

    knowledge_base = {
        "hello":          "Hello! I'm DecoBot, your AI assistant at DecodeLabs. How can I help?",
        "hi":             "Hi there! Welcome to DecodeLabs. What can I do for you?",
        "hey":            "Hey! Ready to help. What's on your mind?",

        "bye":            "Goodbye! Keep building and keep learning. See you next time!",
        "goodbye":        "Take care! Remember: every line of code counts.",

        "who are you":    "I'm DecoBot — a rule-based AI built on pure logic, no magic.",
        "what are you":   "I'm a Rule-Based AI Chatbot. I use a dictionary knowledge base for O(1) responses.",
        "what is your name": "My name is DecoBot. Built with Python, powered by logic.",

        "what is decodelabs": "DecodeLabs is an AI training organization that helps interns build real-world AI systems.",
        "what is this project": "This is Project 1 — a Rule-Based AI Chatbot. It's the foundation of your AI engineering journey.",

        "what is ai":     "AI is the simulation of human intelligence by machines using data, logic, and learning.",
        "what is machine learning": "Machine Learning is when systems learn from data to improve without being explicitly programmed.",

        "help":           "You can ask me: 'who are you', 'what is AI', 'what is decodelabs', or just say hello!",
        "what can you do": "I can answer questions about AI, DecodeLabs, and this project. Type 'help' for hints.",

        "how are you":    "I'm running at 100% uptime. No bugs detected. How about you?",
        "tell me a joke":  "Why do programmers prefer dark mode? Because light attracts bugs!",
        "what is python": "Python is a high-level programming language and the backbone of modern AI development.",
    }

    print("=" * 55)
    print("      DecoBot — Rule-Based AI Chatbot | DecodeLabs")
    print("=" * 55)
    print("  Type 'help' to see what I can answer.")
    print("  Type 'exit' or 'quit' to shut down.")
    print("=" * 55)
    print()

    while True:

        raw_input = input("You: ")

        clean_input = sanitize_input(raw_input)

        if clean_input in ("exit", "quit"):
            print("DecoBot: Shutting down... Goodbye! 👋")
            print("=" * 55)
            break

        if not clean_input:
            print("DecoBot: Please type something!\n")
            continue

        response = get_response(clean_input, knowledge_base)
        print(f"DecoBot: {response}\n")



if __name__ == "__main__":
    run_chatbot()
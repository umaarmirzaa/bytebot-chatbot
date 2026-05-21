# ByteBot | DecodeLabs AI Chatbot
# Day 2: The Brain Knowledge Base and Response Engine

# PHASE 2: Knowledge base
# Dictionary = hash map: O(1) lookup regardless of size
responses = {
    "hello":            "Hey! I'm ByteBot. How can I help you today?",
    "hi":               "Hi there! What's on your mind?",
    "hey":              "Hey! Great to see you. What do you need?",
    "who are you":      "I'm ByteBot — a rule-based AI built at DecodeLabs.",
    "what are you":     "I'm a chatbot powered by pure logic. No neural nets here!",
    "how are you":      "Running at 100% efficiency. All systems go!",
    "what can you do":  "I can answer questions based on my knowledge base. Ask away!",
    "help":             "Try asking: 'hello', 'who are you', 'what is ai', or 'joke'.",
    "what is ai":       "AI is the simulation of human intelligence by machines using logic, data, and algorithms.",
    "what is python":   "Python is a high-level programming language famous for its readability and use in AI/ML.",
    "joke":             "Why do programmers prefer dark mode? Because light attracts bugs!",
    "bye":              "Goodbye! Come back anytime.",
    "goodbye":          "See you later! Stay curious.",
}

# PHASE 3: RESPONSE ENGINE
# .get(key, fallback) handles lookup + fallback in one atomic operation
def get_response(clean_input):
    fallback = "I don't understand that yet. Try typing 'help'."
    return responses.get(clean_input, fallback)

# PHASE 1: INPUT & SANITIZATION
def get_clean_input():
    raw_input = input("You: ")
    return raw_input.lower().strip()

def run_chatbot():
    print("=" * 50)
    print("  ByteBot | Rule-Based AI Chatbot")
    print("  Type 'quit' or 'exit' to shut down.")
    print("=" * 50)

    while True:
        clean_input = get_clean_input()

        if clean_input in ("quit", "exit"):
            print("ByteBot: Shutting down. Goodbye!")
            break

        reply = get_response(clean_input)
        print(f"ByteBot: {reply}")

if __name__ == "__main__":
    run_chatbot()
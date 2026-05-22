# ByteBot | DecodeLabs AI Chatbot
# Complete Full Knowledge Base & Final Polish
# It is an IPO Model
#   INPUT  - Sanitization and Normalization
#   PROCESS - Intent Matching via Dictionary (Hash Map)
#   OUTPUT  - Response Generation with Fallback


# PHASE 2: THE KNOWLEDGE BASE (The Brain)

# A dictionary is a hash map: key → value pairs.
# Lookup is O(1) — instant, regardless of how many rules you add.
# To expand the bot, just add a new line here. No logic to rewrite.

responses = {
    # Greetings
    "hello":        "Hey! I'm ByteBot. How can I help you today?",
    "hi":           "Hi there! What's on your mind?",
    "hey":          "Hey! Great to see you. What do you need?",

    # Identity
    "who are you":  "I'm ByteBot — a rule-based AI built at DecodeLabs.",
    "what are you": "I'm a chatbot powered by pure logic. No neural nets here!",

    # Wellbeing
    "how are you":  "Running at 100% efficiency. All systems go!",
    "are you okay": "Always. I'm a program — I don't have bad days.",

    # Capabilities
    "what can you do":  "I can answer questions based on my knowledge base. Ask away!",
    "help":             "Try asking: 'hello', 'who are you', 'what is ai', or 'joke'.",

    # Knowledge
    "what is ai":        "AI is the simulation of human intelligence by machines using logic, data, and algorithms.",
    "what is python":    "Python is a high-level programming language famous for its readability and use in AI/ML.",
    "what is a chatbot": "A chatbot is a program that simulates conversation using predefined rules or machine learning.",

    # Fun part
    "joke":          "Why do programmers prefer dark mode? Because light attracts bugs!",
    "tell me a joke":"I told a joke about UDP once... I don't know if anyone got it.",

    # endings
    "bye":      "Goodbye! Come back anytime.",
    "goodbye":  "See you later! Stay curious.",
    "see you":  "See you! Keep building.",
}


# PHASE 3: THE RESPONSE ENGINE (The Logic)
# .get(key, fallback) is an atomic operation:
#   If the key exists → return its value
#    If not → return the fallback string
# This change all of chain of if-elif statements.


def get_response(clean_input):
    fallback = "I don't understand that yet. Try typing 'help'."
    return responses.get(clean_input, fallback)


# ------------------------------------------------------------------
# PHASE 1: INPUT & SANITIZATION
# ------------------------------------------------------------------
# .lower()  → converts "HeLLo" to "hello"    (case normalization)
# .strip()  → removes leading/trailing spaces (whitespace handling)
# Together they ensure "  Hello  " and "hello" are treated the same.
# ------------------------------------------------------------------

def get_clean_input():
    raw_input = input("You: ")
    clean_input = raw_input.lower().strip()
    return clean_input


# THE INFINITE LOOP
#
# while True: runs forever
# The only way out is the EXIT STRATEGY: typing 'quit' or 'exit'.
# break terminates the loop cleanly

def run_chatbot():
    print("=" * 50)
    print("  ByteBot | DecodeLabs AI Chatbot | Project 1")
    print("  Type 'quit' or 'exit' to shut down.")
    print("=" * 50)

    while True:

        # PHASE 1: Get and Clean input
        clean_input = get_clean_input()

        # EXIT STRATEGY: check before doing anything else
        if clean_input in ("quit", "exit", "bye bye"):
            print("ByteBot: Shutting down. Session terminated. Goodbye!")
            break

        # PHASE 2 + 3: Match intent and generate response
        reply = get_response(clean_input)
        print(f"ByteBot: {reply}")


# ------------------------------------------------------------------
# ENTRY POINT
# ------------------------------------------------------------------
# This is a Python best practice: only run the chatbot if this file
# is executed directly (not imported as a module by another script).
# ------------------------------------------------------------------

if __name__ == "__main__":
    run_chatbot()
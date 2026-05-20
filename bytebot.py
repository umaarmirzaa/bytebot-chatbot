# ByteBot | DecodeLabs AI Chatbot
# Input Loop & Sanitization

def get_clean_input():
    raw_input = input("You: ")
    return raw_input.lower().strip()

def run_chatbot():
    print("-" * 50)
    print("  ByteBot | Rule-Based AI Chatbot")
    print("  Type 'quit' or 'exit' to shut down.")
    print("-" * 50)

    while True:
        clean_input = get_clean_input()

        if clean_input in ("quit", "exit"):
            print("ByteBot: Shutting down. Goodbye!")
            break

        print("ByteBot: My dictionary needs to be updated to be able to answer that!")

if __name__ == "__main__":
    run_chatbot()
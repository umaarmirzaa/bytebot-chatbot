= ByteBot — Rule-Based AI Chatbot

A rule-based chatbot built during the DecodeLabs AI Industrial Training Program (Batch 2026).  
**Status: ✅ Complete**

## What It Does
ByteBot responds to natural language inputs using a deterministic, rule-based system.  
No machine learning. No hallucinations. Pure logic.

## Architecture: IPO Model
INPUT (Raw text)
→ Sanitization & Normalization (.lower() + .strip())
PROCESS (Intent Matching)
→ Dictionary lookup — O(1) hash map
OUTPUT (Response)
→ Matched response or fallback message

## Key Design Decisions

**Why a dictionary over if-elif?**  
An if-elif chain runs in O(n) — it checks every condition in sequence.  
A dictionary is a hash map: O(1) lookup, instant regardless of scale.  
Adding a new intent is one line. No logic to rewrite.

**Why `.get()` over bracket access?**  
`responses.get(key, fallback)` handles lookup and fallback in a single atomic operation — no KeyError, no extra if-statement.

## Supported Intents

| Category | Triggers |
|----------|----------|
| Greetings | `hello`, `hi`, `hey` |
| Identity | `who are you`, `what are you` |
| Wellbeing | `how are you`, `are you okay` |
| Capabilities | `what can you do`, `help` |
| Knowledge | `what is ai`, `what is python`, `what is a chatbot` |
| Fun | `joke`, `tell me a joke` |
| Farewells | `bye`, `goodbye`, `see you` |

## How to Run

```bash
python bytebot.py
```
Type any supported intent and press Enter. Type `quit` or `exit` to shut down.

## Concepts Demonstrated
- IPO model architecture
- Hash maps / dictionaries (O(1) vs O(n) complexity)
- Input sanitization and normalization
- Infinite loops with clean exit strategy
- Separation of concerns (3 distinct functions)

## Built With
- Python 3 — no external libraries

## Part of
DecodeLabs AI Industrial Training Kit · Batch 2026
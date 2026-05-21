# ByteBot — Rule-Based AI Chatbot

A rule-based chatbot built during the DecodeLabs AI Industrial Training Program (Batch 2026).

## Status
🔨 **In Progress** — Day 2 of 3

## Architecture
This project follows the IPO (Input → Process → Output) model.

| Phase | Component | Description |
|-------|-----------|-------------|
| Input | Sanitization | `lower()` + `strip()` for normalization |
| Process | Knowledge Base | Python dictionary (hash map, O(1) lookup) |
| Output | Response Engine | `.get()` with fallback for unknown inputs |

## Progress
- [x] Input loop with sanitization
- [x] Exit strategy
- [x] Knowledge base (responses dictionary — 12 intents)
- [x] Response engine with fallback
- [ ] Final polish, extended vocabulary, and documentation

## Supported Intents
`hello` · `hi` · `hey` · `who are you` · `how are you` · `what can you do` · `help` · `what is ai` · `what is python` · `joke` · `bye` · `goodbye`

## How to Run
```bash
python bytebot.py
```

## Tech Stack
- Python 3
- No external libraries — pure logic
# ByteBot — Rule-Based AI Chatbot

A rule-based chatbot built during the DecodeLabs AI Industrial Training Program (Batch 2026).

## Status
🔨 **In Progress** — Day 1 of 3

## Architecture
This project follows the IPO (Input → Process → Output) model.

## Progress
- [x] Input loop with sanitization (`lower()` + `strip()`)
- [x] Exit strategy (`quit` / `exit` commands)
- [ ] Knowledge base (responses dictionary)
- [ ] Response engine (`.get()` method with fallback)

## How to Run
```bash
python bytebot.py
```

## Tech Stack
- Python 3
- No external libraries — pure logic
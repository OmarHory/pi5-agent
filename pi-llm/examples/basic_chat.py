#!/usr/bin/env python3
"""Basic example: Single prompt to the LLM."""

import ollama

response = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[{"role": "user", "content": "What is a Raspberry Pi?"}],
)

print(response["message"]["content"])

"""Example: Streaming response for real-time output."""

import ollama

print("Streaming response:")
print("-" * 40)

for chunk in ollama.chat(
    model="qwen2.5:1.5b",
    messages=[{"role": "user", "content": "Write a story about Jordan."}],
    stream=True,
):
    print(chunk["message"]["content"], end="", flush=True)

print("\n" + "-" * 40)

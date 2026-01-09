#!/usr/bin/env python3
"""Benchmark: Measure tokens per second on your Pi 5."""

import time
import ollama

PROMPT = "Explain what an LLM is in exactly 100 words."
MODEL = "qwen2.5:1.5b"


def benchmark():
    print(f"Model: {MODEL}")
    print(f"Prompt: {PROMPT}")
    print("-" * 50)

    start = time.perf_counter()
    token_count = 0
    first_token_time = None

    for chunk in ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": PROMPT}],
        stream=True,
    ):
        if first_token_time is None:
            first_token_time = time.perf_counter()

        content = chunk["message"]["content"]
        print(content, end="", flush=True)
        token_count += 1  # approximate: 1 chunk ≈ 1 token

    end = time.perf_counter()

    total_time = end - start
    ttft = first_token_time - start if first_token_time else 0
    generation_time = end - first_token_time if first_token_time else total_time
    tokens_per_sec = token_count / generation_time if generation_time > 0 else 0

    print("\n" + "-" * 50)
    print(f"Time to first token: {ttft:.2f}s")
    print(f"Total time: {total_time:.2f}s")
    print(f"Tokens generated: ~{token_count}")
    print(f"Speed: ~{tokens_per_sec:.1f} tokens/sec")


if __name__ == "__main__":
    benchmark()

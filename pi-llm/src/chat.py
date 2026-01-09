"""Simple chat interface for Ollama on Raspberry Pi 5."""

import ollama

DEFAULT_MODEL = "llama3.2:1b"
DEFAULT_MODEL = 'smollm:135m'


def chat(prompt: str, model: str = DEFAULT_MODEL, stream: bool = True) -> str:
    """Send a prompt to the LLM and get a response.

    Args:
        prompt: The user's message
        model: Model name to use
        stream: Whether to stream the response

    Returns:
        The model's response text
    """
    if stream:
        response_text = ""
        for chunk in ollama.chat(
            model=model,
            messages=[{"role": "system", "content": "you are a mathematician"},
                {"role": "user", "content": prompt}],
            stream=True,
        ):
            content = chunk["message"]["content"]
            print(content, end="", flush=True)
            response_text += content
        print()  # newline after streaming
        return response_text
    else:
        response = ollama.chat(
            model=model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response["message"]["content"]


def chat_with_history(messages: list[dict], model: str = DEFAULT_MODEL) -> str:
    """Chat with conversation history.

    Args:
        messages: List of {"role": "user"|"assistant", "content": "..."} dicts
        model: Model name to use

    Returns:
        The model's response text
    """
    response = ollama.chat(model=model, messages=messages)
    return response["message"]["content"]


def list_models() -> list[str]:
    """List available models."""
    models = ollama.list()
    return models


if __name__ == "__main__":
    print(f"Available models: {list_models()}")
    print(f"\nUsing: {DEFAULT_MODEL}")
    print("-" * 40)

    while True:
        try:
            user_input = input("\nYou: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ("quit", "exit", "q"):
                break
            print("\nAssistant: ", end="")
            chat(user_input)
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

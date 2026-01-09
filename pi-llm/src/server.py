"""FastAPI server wrapping Ollama for REST API access."""

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import ollama

app = FastAPI(title="Pi5 LLM API", description="Edge LLM on Raspberry Pi 5")

DEFAULT_MODEL = "qwen2.5:1.5b"
DEFAULT_MODEL = "llama3.2:1b "


class ChatRequest(BaseModel):
    prompt: str
    model: str = DEFAULT_MODEL
    system: str | None = None


class ChatResponse(BaseModel):
    response: str
    model: str


@app.get("/")
def root():
    return {"status": "ok", "message": "Pi5 LLM API running"}


@app.get("/models")
def list_models():
    """List available models."""
    models = ollama.list()
    return {"models": [m["name"] for m in models["models"]]}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Send a message and get a response."""
    messages = []
    if request.system:
        messages.append({"role": "system", "content": request.system})
    messages.append({"role": "user", "content": request.prompt})

    response = ollama.chat(model=request.model, messages=messages)
    return ChatResponse(
        response=response["message"]["content"],
        model=request.model,
    )


@app.post("/chat/stream")
def chat_stream(request: ChatRequest):
    """Stream a chat response."""
    messages = []
    if request.system:
        messages.append({"role": "system", "content": request.system})
    messages.append({"role": "user", "content": request.prompt})

    def generate():
        for chunk in ollama.chat(
            model=request.model,
            messages=messages,
            stream=True,
        ):
            yield chunk["message"]["content"]

    return StreamingResponse(generate(), media_type="text/plain")


@app.get("/health")
def health():
    """Health check endpoint."""
    try:
        ollama.list()
        return {"status": "healthy", "ollama": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

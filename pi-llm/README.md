# Pi5 Edge LLM

A simple project to host a small LLM on Raspberry Pi 5 using Ollama.

## Setup

```bash
# Activate virtual environment
source venv/bin/activate

# (Ollama should already be running as a service)
```

## Usage

### Interactive Chat
```bash
python src/chat.py
```

### Run Examples
```bash
python examples/basic_chat.py     # Single prompt
python examples/streaming.py      # Streaming output
python examples/benchmark.py      # Measure tokens/sec
```

### Start API Server
```bash
python src/server.py
# Then visit http://localhost:8000/docs for Swagger UI
```

### API Endpoints
- `GET /` - Status check
- `GET /models` - List available models
- `POST /chat` - Send prompt, get response
- `POST /chat/stream` - Streaming response
- `GET /health` - Health check

## Ollama Commands

```bash
ollama list                    # Show downloaded models
ollama pull gemma3:1b          # Download another model
ollama run qwen2.5:1.5b        # Interactive CLI chat
ollama rm <model>              # Remove a model
```

## Model Recommendations for Pi 5 (8GB)

| Model | Size | Speed | Best For |
|-------|------|-------|----------|
| gemma3:1b | ~1GB | Fastest | Quick responses |
| qwen2.5:1.5b | ~1GB | Fast | Good balance |
| llama3.2:3b | ~2GB | Medium | Better reasoning |
| phi4-mini | ~2.5GB | Medium | Code tasks |

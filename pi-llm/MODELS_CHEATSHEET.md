# Ollama Models Cheatsheet for Raspberry Pi 5

## Tiny Models (Under 1B Parameters)

| Model | Params | File Size | RAM Usage | Speed (tok/s) | Context | Best For |
|-------|--------|-----------|-----------|---------------|---------|----------|
| `smollm:135m` | 135M | ~75MB | ~300MB | 40-60 | 2K | Ultra-tiny, experiments |
| `smollm:360m` | 360M | ~200MB | ~500MB | 30-45 | 2K | Tiny but usable |
| `qwen:0.5b` | 500M | ~400MB | ~800MB | 25-35 | 32K | Smallest Qwen |
| `qwen2.5:0.5b` | 500M | ~400MB | ~800MB | 25-35 | 32K | Smallest Qwen 2.5 |

**Note:** Sub-1B models are fast but have limited reasoning ability. Good for testing, simple tasks, or extreme resource constraints.

---

## Small Models (1B - 2B Parameters)

| Model | Params | File Size | RAM Usage | Speed (tok/s) | Context | Best For |
|-------|--------|-----------|-----------|---------------|---------|----------|
| `gemma3:1b` | 1B | ~0.6GB | ~1.5GB | 15-20 | 8K | Fastest 1B |
| `llama3.2:1b` | 1B | ~0.7GB | ~2GB | 10-15 | 128K | Good general use |
| `tinyllama` | 1.1B | ~0.6GB | ~1.5GB | 15-20 | 2K | Very fast, small ctx |
| `qwen2.5:1.5b` | 1.5B | ~1GB | ~1.5GB | 6-8 | 32K | Best balance |
| `smollm2:1.7b` | 1.7B | ~1GB | ~3GB | 5-7 | 8K | Compact & capable |
| `gemma2:2b` | 2B | ~1.6GB | ~3GB | 5-8 | 8K | Good quality |

---

## Medium Models (3B - 4B Parameters)

| Model | Params | File Size | RAM Usage | Speed (tok/s) | Context | Best For |
|-------|--------|-----------|-----------|---------------|---------|----------|
| `qwen2.5:3b` | 3B | ~2GB | ~4GB | 4-6 | 32K | Better reasoning |
| `llama3.2:3b` | 3B | ~2GB | ~4GB | 4-5 | 128K | Best accuracy |
| `phi3:mini` | 3.8B | ~2.3GB | ~4GB | 3-5 | 4K/128K | Code, reasoning |
| `phi4-mini` | 3.8B | ~2.5GB | ~5GB | 2-4 | 16K | Latest Phi |

---

## Larger Models (7B+ Parameters) - Usable but Slow

| Model | Params | File Size | RAM Usage | Speed (tok/s) | Context | Best For |
|-------|--------|-----------|-----------|---------------|---------|----------|
| `mistral:7b` | 7B | ~4GB | ~6GB | 1-2 | 32K | Slow but capable |
| `llama3.1:8b` | 8B | ~4.7GB | ~6GB | 1-2 | 128K | Slow, high quality |

---

## What "100% CPU" Means

When `ollama ps` shows `100% CPU`:
- **It means the model runs entirely on CPU** (no GPU acceleration)
- Raspberry Pi 5 has no CUDA GPU, so all inference is CPU-based
- This is normal and expected on Pi 5
- If you had a GPU, it would show something like `50% GPU / 50% CPU`

---

## Context Window Explained

**Context = how much text the model can "remember" in a conversation**

| Context Size | Rough Equivalent |
|--------------|------------------|
| 2K tokens | ~1,500 words |
| 4K tokens | ~3,000 words |
| 8K tokens | ~6,000 words |
| 32K tokens | ~24,000 words |
| 128K tokens | ~96,000 words |

**Important:** Ollama defaults to 2048 context. To use more:
```bash
# Set context when running
ollama run qwen2.5:1.5b --ctx 8192

# Or via API
curl http://localhost:11434/api/generate -d '{
  "model": "qwen2.5:1.5b",
  "prompt": "hello",
  "options": {"num_ctx": 8192}
}'
```

**Warning:** Larger context = more RAM usage!

---

## RAM Estimation Formulas

### Quick Rule (Q4 Quantized Models)

```
RAM ≈ Parameters (in B) × 0.5 GB × 1.2
```

| Quantization | Bytes per Param | 7B Model Example |
|--------------|-----------------|------------------|
| FP32 | 4 bytes | 28 GB |
| FP16 | 2 bytes | 14 GB |
| Q8 | 1 byte | 7 GB |
| Q4 (default) | 0.5 bytes | 3.5 GB |

### Full Formula (with context)

```
Total RAM = (Params_B × 0.5) × 1.2 + (Context_K × Params_B × 0.015)
             ↑ model weights           ↑ KV cache overhead
```

### Quick Reference by Model Size

| Model Size | Q4 RAM (4K ctx) | Q4 RAM (32K ctx) |
|------------|-----------------|------------------|
| 1B | ~1 GB | ~1.5 GB |
| 3B | ~2 GB | ~3 GB |
| 7B | ~4 GB | ~7 GB |
| 13B | ~8 GB | ~12 GB |
| 34B | ~20 GB | ~28 GB |
| 70B | ~40 GB | ~55 GB |

### Context Overhead by Model Size

| Model Size | Overhead per 1K ctx |
|------------|---------------------|
| <1B params | ~10-15 MB |
| 1-3B params | ~25-50 MB |
| 7B params | ~100-150 MB |
| 13B+ params | ~200-400 MB |

### Real Measurements from this Pi 5

- qwen2.5:1.5b @ 4K context → 1.1 GB
- qwen2.5:1.5b @ 8K context → 1.2 GB
- Actual overhead: ~25MB per 1K tokens

---

## Speed Tiers for Pi 5

| Speed | Tokens/sec | Feel | Models |
|-------|------------|------|--------|
| Blazing | 30-60 | Instant | smollm:135m, smollm:360m |
| Fast | 15-25 | Instant | gemma3:1b, tinyllama, qwen:0.5b |
| Good | 8-15 | Responsive | llama3.2:1b, qwen2.5:1.5b |
| Usable | 4-8 | Slight delay | 2-3B models |
| Slow | 1-4 | Noticeable wait | 7-8B models |

---

## Recommended Models by Use Case

| Use Case | Recommended Model | Why |
|----------|-------------------|-----|
| **Chat assistant** | qwen2.5:1.5b | Good balance |
| **Quick responses** | gemma3:1b | Fastest |
| **Code help** | phi3:mini | Trained for code |
| **Long documents** | llama3.2:1b | 128K context |
| **Best quality** | llama3.2:3b | Most accurate |
| **Multilingual** | qwen2.5:3b | Best non-English |
| **Minimal resources** | qwen2.5:0.5b | Smallest usable |
| **Ultra minimal** | smollm:135m | Tiniest (limited) |

---

## Quick Commands

```bash
# List downloaded models
ollama list

# Check running models + RAM
ollama ps

# Download a model
ollama pull gemma3:1b

# Run interactive chat
ollama run qwen2.5:1.5b

# Remove a model
ollama rm modelname

# Check Ollama service
systemctl status ollama
```

---

## Models NOT Recommended for Pi 5 (8GB)

| Model | Params | Why |
|-------|--------|-----|
| llama3:70b | 70B | Way too large |
| mixtral:8x7b | 47B | Too large |
| deepseek-r1:14b | 14B | Needs 16GB Pi |
| qwen2.5:14b | 14B | Needs 16GB Pi |
| codellama:34b | 34B | Too large |

---

## Performance Tips

1. **Use smaller context** if you don't need long memory
2. **Close other apps** to free RAM
3. **Use quantized models** (default in Ollama)
4. **Active cooling** - keep Pi cool for sustained performance
5. **SSD over SD card** - faster model loading

---

## Sources

- [Stratosphere Lab - LLM Performance on Pi 5](https://www.stratosphereips.org/blog/2025/6/5/how-well-do-llms-perform-on-a-raspberry-pi-5)
- [It's FOSS - 9 LLMs on Raspberry Pi 5](https://itsfoss.com/llms-for-raspberry-pi/)
- [Collabnix - Ollama Models Guide 2025](https://collabnix.com/best-ollama-models-in-2025-complete-performance-comparison/)
- [GitHub - LLM Context Limits](https://github.com/taylorwilsdon/llm-context-limits)

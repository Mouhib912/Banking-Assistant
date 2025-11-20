# Ollama Setup Guide

## Setup Steps

### 1. Install Ollama (if downloading now, wait for completion)

Already running via winget. Once complete, Ollama will start automatically.

### 2. Pull the Llama 2 model

Open a new terminal and run:

```powershell
ollama pull llama2
```

This downloads ~3.8GB. Wait for completion.

### 3. Verify Ollama is running

```powershell
ollama list
```

You should see `llama2` in the list.

### 4. Rebuild Docker image

```powershell
docker-compose build
```

### 5. Run the assistant

```powershell
.\run.ps1 start
```

## Why Ollama?

- **No HuggingFace account needed**
- **Runs locally** on your machine
- **Fast** with optimized inference
- **Easy model management** (pull/list/remove)
- **Multi-language support** (Arabic, French, English)

## Available Models

Change model in `config.json`:

```json
{
  "model": {
    "name": "llama2",       // or "mistral", "mixtral", "phi"
    "type": "ollama"
  }
}
```

Popular options:
- `llama2` - 3.8GB, good general purpose
- `mistral` - 4.1GB, fast and accurate
- `phi` - 1.6GB, lightweight
- `mixtral` - 26GB, very powerful

Pull any model with: `ollama pull <model-name>`

# Tunisian Banking AI Assistant

AI chatbot for Tunisian banking regulations using local LLM with Ollama, PDF crawling, and web search.

## Architecture

```
User Query → Router → ChromaDB Vector Search → Confidence Check → PDF/Web/Model → Ollama (llama2) → Response
```

**Components:**
- **PDF Crawler**: Downloads 432+ PDFs from 14 Tunisian banking sources (BCT, CTAF, FATF)
- **Document Processor**: LangChain RecursiveCharacterTextSplitter (1000 char chunks, 200 overlap)
- **ChromaDB**: Persistent vector database with metadata tracking
- **Hybrid Search**: Semantic search with multilingual embeddings (AR/FR/EN)
- **Brave Search**: Web search fallback for low-confidence queries
- **Ollama**: Local llama2 LLM server (no API keys, fully offline)
- **Router**: Smart query routing with confidence threshold (0.6)

## Prerequisites

- Docker and Docker Compose
- Brave Search API key: https://brave.com/search/api/

## Quick Start

### 1. Configure Environment

Create `.env` file:
```bash
BRAVE_API_KEY=your_actual_api_key_here
```

### 2. Build and Start Ollama

```powershell
docker-compose build
docker-compose up -d ollama
docker exec ollama-server ollama pull llama2
```

### 3. Setup System (Download PDFs & Build Index)

```powershell
docker-compose run --rm banking-assistant python main.py setup
```

This will:
- Crawl 432 PDFs from BCT and other sources
- Process PDFs with semantic chunking
- Build ChromaDB vector index with metadata
- Takes ~10-15 minutes on first run

### 4. Run Chatbot

**Interactive Mode:**
```powershell
docker-compose run --rm banking-assistant python main.py
```

**Single Query:**
```powershell
docker-compose run --rm banking-assistant python main.py query "What are KYC requirements in Tunisia?"
```

## Manual Docker Usage

### Start Ollama Service
```powershell
docker-compose up -d ollama
```

### Check Ollama Status
```powershell
docker exec ollama-server ollama list
```

### Rebuild After Code Changes
```powershell
docker-compose build
```

### Stop All Services
```powershell
docker-compose down
```

## Configuration

Edit `config.json`:
- `pdf_sources`: Add/remove crawl URLs
- `confidence_threshold`: Adjust PDF search sensitivity (0-1)
- `model.name`: Change Ollama model (llama2, mistral, etc)
- `model.max_length`: Response token limit (256)

## Project Structure

```
Banking Assistant/
├── src/
│   ├── pdf_crawler.py           # Downloads PDFs from configured sources
│   ├── document_processor.py    # Smart chunking with LangChain
│   ├── hybrid_search.py         # ChromaDB vector search
│   ├── brave_search.py          # Web search API integration
│   ├── llama_manager.py         # Ollama API client
│   └── router.py                # Query routing logic
├── data/
│   ├── pdfs/                    # Downloaded PDF files (432+)
│   └── chroma_db/               # Persistent vector database
├── main.py                      # Entry point
├── config.json                  # Configuration
├── docker-compose.yml           # Multi-container orchestration
└── Dockerfile                   # Python environment
```

## Tech Stack

- **LLM**: Ollama + llama2 (local, offline)
- **Vector DB**: ChromaDB (persistent storage)
- **Embeddings**: sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- **Text Processing**: LangChain RecursiveCharacterTextSplitter
- **Web Search**: Brave Search API
- **PDF Processing**: pypdf
- **Container**: Docker + docker-compose

## How It Works

1. User query → Router analyzes intent
2. ChromaDB semantic search across 432 PDFs
3. If confidence > 0.6 → Use PDF context
4. If confidence < 0.6 → Fallback to Brave web search
5. Context + query → Ollama llama2
6. Generate response with source citations

## Features

- **Offline Operation**: Ollama runs locally (no cloud API calls)
- **Persistent Storage**: ChromaDB saves index between restarts
- **Smart Chunking**: Preserves context boundaries (paragraphs, sentences)
- **Metadata Tracking**: Source file, page numbers for citations
- **Multilingual**: Supports Arabic, French, English
- **Hybrid Search**: PDF documents + real-time web search
- **Production Ready**: Docker containerized, configurable, scalable

## Improvements Over Basic RAG

- ChromaDB vs FAISS (persistent, metadata-aware)
- Semantic chunking vs fixed splits (better context)
- Ollama vs HuggingFace (no auth, easier setup)
- LangChain text splitters (preserves structure)
- Hybrid search (local + web)

## Data Sources

432+ PDFs from:
- Banque Centrale de Tunisie (BCT)
- Conseil du Marché Financier (CMF)
- Association Professionnelle Tunisienne des Banques (APBT)
- Ministry of Finance
- FATF-GAFI
- World Bank Tunisia
- Basel Committee publications

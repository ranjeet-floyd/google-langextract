# Quick Start Guide

## 🚀 Getting Started

This demo showcases Google's LangExtract library with local Ollama models - no API keys required!

### 1. Prerequisites

- **Python 3.10+**
- **Ollama** (for running local LLMs)
- **macOS/Linux** (recommended)

### 2. Install Ollama

```bash
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.ai/install.sh | sh
```

### 3. Start Ollama and Pull a Model

```bash
# Start Ollama server (keep this running)
ollama serve

# In another terminal, pull a model
ollama pull llama3.2:3b
# or for smaller model:
ollama pull gemma2:2b
```

### 4. Install Python Dependencies

```bash
pip install langextract requests
```

### 5. Run the Demos

```bash
# Run all demos with interactive menu
python3 run_demos.py

# Or run individual demos
python3 examples/literary_analysis.py
python3 examples/news_analysis.py
python3 examples/medical_demo.py
python3 examples/product_reviews.py
python3 examples/document_summarizer.py
```

### 6. View Results

- Check the `outputs/` directory for generated visualizations
- Open `.html` files in your browser to explore interactive results
- View `.jsonl` files for raw extraction data

## 🎯 What Each Demo Does

1. **Literary Analysis** - Extracts characters, emotions, and relationships from Shakespeare
2. **News Analysis** - Identifies entities, people, and organizations in news articles  
3. **Medical Demo** - Extracts medications and conditions (demo purposes only)
4. **Product Reviews** - Analyzes features and sentiments in product reviews
5. **Document Summary** - Extracts key metrics and insights from business documents

## 🔧 Troubleshooting

**Ollama not found:**
```bash
ollama --version
# If not found, install Ollama first
```

**No models available:**
```bash
ollama list
# If empty, pull a model:
ollama pull llama3.2:3b
```

**Python import errors:**
```bash
pip install langextract requests
```

**Ollama server not running:**
```bash
ollama serve
# Keep this terminal open
```

## 📊 Features Demonstrated

- ✅ **Local LLM Processing** - No cloud APIs needed
- ✅ **Structured Extraction** - JSON output with precise source grounding
- ✅ **Interactive Visualization** - HTML files with highlighted text
- ✅ **Multiple Extraction Passes** - Improved recall through multiple runs
- ✅ **Flexible Schemas** - Define custom extraction categories
- ✅ **Batch Processing** - Handle large documents efficiently

## 🎨 Interactive Visualizations

Each demo generates an interactive HTML visualization that allows you to:
- Hover over highlighted text to see extraction details
- Filter by extraction categories
- Navigate through extractions with animation controls
- Export results for further analysis

Enjoy exploring LangExtract with local Ollama models! 🎉

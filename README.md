# LangExtract Demo Application with Local Ollama

This demo application showcases the capabilities of Google's LangExtract library using local Ollama models. LangExtract is a Python library that uses LLMs to extract structured information from unstructured text documents with precise source grounding and interactive visualization.

## Features Demonstrated

1. **Character and Emotion Extraction** - Extract characters, emotions, and relationships from literary text
2. **News Article Analysis** - Extract entities, topics, and sentiment from news articles
3. **Medical Information Extraction** - Extract medications, dosages, and medical entities (demo purposes only)
4. **Product Review Analysis** - Extract product features, sentiments, and ratings
5. **Document Summarization** - Extract key points and themes from documents
6. **Interactive Visualization** - Generate HTML visualizations of all extractions

## Prerequisites

1. **Python 3.10+** - Required for LangExtract
2. **Ollama** - Local LLM server for running models locally
3. **Compatible Ollama Model** - We'll use Llama 3.2 or Gemma 2

### Installing Ollama

```bash
# macOS
brew install ollama

# Start Ollama service
ollama serve

# Pull a compatible model (in another terminal)
ollama pull llama3.2:3b
# or
ollama pull gemma2:2b
```

## Installation

1. Install the required packages:
```bash
pip install langextract requests
```

2. Verify Ollama is running:
```bash
curl http://localhost:11434/api/version
```

## Project Structure

```
├── README.md
├── requirements.txt
├── examples/
│   ├── literary_analysis.py       # Character and emotion extraction
│   ├── news_analysis.py          # News article entity extraction
│   ├── medical_demo.py           # Medical information extraction
│   ├── product_reviews.py        # Product review analysis
│   └── document_summarizer.py    # Document summarization
├── sample_data/
│   ├── sample_news.txt
│   ├── sample_medical.txt
│   ├── sample_reviews.txt
│   └── sample_document.txt
├── outputs/                      # Generated visualizations and results
└── utils/
    └── ollama_helper.py          # Utility functions for Ollama
```

## Usage

Run any of the example scripts:

```bash
# Literary analysis example
python examples/literary_analysis.py

# News analysis example
python examples/news_analysis.py

# Medical demo (for demonstration only)
python examples/medical_demo.py

# Product review analysis
python examples/product_reviews.py

# Document summarization
python examples/document_summarizer.py
```

Each script will:
1. Use the local Ollama model for extraction
2. Generate structured data from the input text
3. Create interactive HTML visualizations
4. Save results to the `outputs/` directory

## Key Features of LangExtract with Ollama

- **Local Processing**: No API keys required, all processing happens locally
- **Precise Source Grounding**: Every extraction is mapped to its exact location in the source text
- **Interactive Visualization**: Generated HTML files allow you to explore extractions in context
- **Flexible Schema**: Define your own extraction schemas with examples
- **Multiple Passes**: Improve recall through multiple extraction passes
- **Parallel Processing**: Process large documents efficiently

## Model Configuration

The demo uses local Ollama models configured as follows:
- **Model**: llama3.2:3b (or gemma2:2b)
- **Temperature**: 0.3 (for consistent results)
- **Format**: JSON structured output
- **Context**: 4096 tokens

## Disclaimer

The medical extraction examples are for demonstration purposes only and should not be used for actual medical advice or diagnosis.

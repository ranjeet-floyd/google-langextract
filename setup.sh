#!/bin/bash

# Setup script for LangExtract Demo with Ollama

echo "🎯 LangExtract Demo Setup with Local Ollama"
echo "==========================================="

# Check if Python 3.10+ is available
echo "🐍 Checking Python version..."
python_version=$(python3 --version 2>&1 | cut -d' ' -f2)
echo "Python version: $python_version"

# Check if Ollama is installed
echo "🦙 Checking Ollama installation..."
if command -v ollama &> /dev/null; then
    echo "✅ Ollama is installed"
    ollama --version
else
    echo "❌ Ollama is not installed"
    echo "💡 Please install Ollama first:"
    echo "   brew install ollama  # on macOS"
    echo "   or visit: https://ollama.ai"
    exit 1
fi

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip3 install langextract requests

# Check if Ollama is running
echo "🔍 Checking if Ollama server is running..."
if curl -s http://localhost:11434/api/version &> /dev/null; then
    echo "✅ Ollama server is running"
else
    echo "⚠️  Ollama server is not running"
    echo "💡 Starting Ollama server in background..."
    nohup ollama serve > ollama.log 2>&1 &
    sleep 3
    
    if curl -s http://localhost:11434/api/version &> /dev/null; then
        echo "✅ Ollama server started successfully"
    else
        echo "❌ Failed to start Ollama server"
        echo "💡 Try manually running: ollama serve"
        exit 1
    fi
fi

# Pull recommended models
echo "🔄 Checking for recommended models..."
models=("llama3.2:3b" "gemma2:2b")

for model in "${models[@]}"; do
    echo "Checking model: $model"
    if ollama list | grep -q "$model"; then
        echo "✅ Model $model is already available"
        break
    else
        echo "🔄 Pulling model: $model"
        if ollama pull "$model"; then
            echo "✅ Successfully pulled $model"
            break
        else
            echo "⚠️  Failed to pull $model, trying next..."
        fi
    fi
done

# Create outputs directory
echo "📁 Creating outputs directory..."
mkdir -p outputs

# Test the setup
echo "🧪 Testing setup..."
python3 -c "
import sys
try:
    import langextract as lx
    print('✅ LangExtract imported successfully')
    
    from utils.ollama_helper import check_ollama_running, list_available_models
    if check_ollama_running():
        models = list_available_models()
        if models:
            print(f'✅ Ollama is working with {len(models)} model(s)')
        else:
            print('⚠️  Ollama is running but no models found')
    else:
        print('❌ Ollama is not accessible')
        sys.exit(1)
        
except ImportError as e:
    print(f'❌ Import error: {e}')
    sys.exit(1)
except Exception as e:
    print(f'❌ Setup test failed: {e}')
    sys.exit(1)
"

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 Setup completed successfully!"
    echo "================================"
    echo "📋 Next steps:"
    echo "   1. Run: python3 run_demos.py"
    echo "   2. Or run individual demos:"
    echo "      python3 examples/literary_analysis.py"
    echo "      python3 examples/news_analysis.py"
    echo "      python3 examples/medical_demo.py"
    echo "      python3 examples/product_reviews.py"
    echo "      python3 examples/document_summarizer.py"
    echo ""
    echo "🌐 Generated visualizations will be saved to the outputs/ directory"
    echo "💡 Open the HTML files in your browser to explore the results!"
else
    echo "❌ Setup failed. Please check the error messages above."
    exit 1
fi

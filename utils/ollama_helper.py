"""
Utility functions for working with Ollama models in LangExtract.
"""

import requests
import time
from typing import List, Dict, Any


def check_ollama_running(host: str = "http://localhost:11434") -> bool:
    """Check if Ollama server is running."""
    try:
        response = requests.get(f"{host}/api/version", timeout=5)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False


def list_available_models(host: str = "http://localhost:11434") -> List[str]:
    """List all available models in Ollama."""
    try:
        response = requests.get(f"{host}/api/tags", timeout=10)
        if response.status_code == 200:
            data = response.json()
            return [model["name"] for model in data.get("models", [])]
        return []
    except requests.exceptions.RequestException:
        return []


def ensure_model_available(model_name: str, host: str = "http://localhost:11434") -> bool:
    """Ensure a model is available, attempt to pull if not found."""
    available_models = list_available_models(host)
    
    if model_name in available_models:
        print(f"✅ Model '{model_name}' is already available")
        return True
    
    print(f"🔄 Model '{model_name}' not found. Attempting to pull...")
    try:
        # Attempt to pull the model
        response = requests.post(
            f"{host}/api/pull",
            json={"name": model_name},
            timeout=300  # 5 minutes timeout for pulling
        )
        
        if response.status_code == 200:
            print(f"✅ Successfully pulled model '{model_name}'")
            return True
        else:
            print(f"❌ Failed to pull model '{model_name}': {response.status_code}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error pulling model '{model_name}': {e}")
        return False


def get_recommended_model() -> str:
    """Get the recommended model based on what's available."""
    recommended_models = [
        "llama3.1:8b",        # Available and good
        "mistral:latest",     # Available and good
        "gemma3:latest",      # Available
        "llama3.2:3b",
        "gemma2:2b", 
        "llama3.2:1b",
        "phi3:mini",
        "qwen2.5:1.5b"
    ]
    
    available = list_available_models()
    
    for model in recommended_models:
        if model in available:
            return model
    
    # Fallback to any available model that's suitable for general text processing
    suitable_models = [m for m in available if not any(skip in m.lower() for skip in ['embed', 'coder', 'chatqa'])]
    if suitable_models:
        return suitable_models[0]
    
    # Last resort - use any available model
    if available:
        return available[0]
    
    raise RuntimeError("No Ollama models available and unable to pull recommended models")
def test_model_inference(model_name: str, host: str = "http://localhost:11434") -> bool:
    """Test if a model can perform basic inference."""
    try:
        response = requests.post(
            f"{host}/api/generate",
            json={
                "model": model_name,
                "prompt": "Hello, world!",
                "stream": False,
                "format": "json"
            },
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            return bool(data.get("response"))
        return False
        
    except requests.exceptions.RequestException:
        return False


def print_system_info():
    """Print system information for debugging."""
    print("🔍 Ollama System Information")
    print("-" * 40)
    
    if check_ollama_running():
        print("✅ Ollama server is running")
        
        models = list_available_models()
        if models:
            print(f"📋 Available models ({len(models)}):")
            for model in models:
                print(f"  - {model}")
        else:
            print("⚠️  No models found")
            
        try:
            recommended = get_recommended_model()
            print(f"🎯 Recommended model: {recommended}")
        except RuntimeError as e:
            print(f"❌ {e}")
            
    else:
        print("❌ Ollama server is not running")
        print("💡 Start Ollama with: ollama serve")
    
    print("-" * 40)


if __name__ == "__main__":
    print_system_info()

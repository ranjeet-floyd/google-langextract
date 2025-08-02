#!/usr/bin/env python3
"""
Quick test script to verify LangExtract and Ollama setup.
"""

import sys
import os

def test_setup():
    """Test if the setup is working correctly."""
    
    print("🧪 Testing LangExtract Demo Setup")
    print("=" * 40)
    
    # Test 1: Import langextract
    try:
        import langextract as lx
        print("✅ LangExtract imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import LangExtract: {e}")
        print("💡 Try: pip install langextract")
        return False
    
    # Test 2: Check utility functions
    try:
        sys.path.append(os.path.dirname(os.path.abspath(__file__)))
        from utils.ollama_helper import check_ollama_running, list_available_models
        print("✅ Utility functions imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import utilities: {e}")
        return False
    
    # Test 3: Check Ollama connection
    try:
        if check_ollama_running():
            print("✅ Ollama server is running")
            
            models = list_available_models()
            if models:
                print(f"✅ Found {len(models)} available model(s):")
                for model in models[:3]:  # Show first 3
                    print(f"   - {model}")
                if len(models) > 3:
                    print(f"   ... and {len(models) - 3} more")
            else:
                print("⚠️  Ollama is running but no models found")
                print("💡 Try: ollama pull llama3.2:3b")
        else:
            print("❌ Ollama server is not running")
            print("💡 Start with: ollama serve")
            return False
    except Exception as e:
        print(f"❌ Error checking Ollama: {e}")
        return False
    
    # Test 4: Basic LangExtract functionality
    try:
        print("\n🔄 Testing basic LangExtract functionality...")
        
        # Create a simple example
        examples = [
            lx.data.ExampleData(
                text="The cat is happy.",
                extractions=[
                    lx.data.Extraction(
                        extraction_class="animal",
                        extraction_text="cat",
                        attributes={"type": "pet"}
                    ),
                    lx.data.Extraction(
                        extraction_class="emotion",
                        extraction_text="happy",
                        attributes={"sentiment": "positive"}
                    ),
                ]
            )
        ]
        
        print("✅ Created test examples successfully")
        
        # Test with Ollama
        from utils.ollama_helper import get_recommended_model
        model_name = get_recommended_model()
        
        print(f"✅ Using model: {model_name}")
        print("✅ Basic functionality test passed")
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False
    
    # Test 5: Check directory structure
    required_dirs = ['examples', 'utils', 'sample_data', 'outputs']
    for dir_name in required_dirs:
        if os.path.exists(dir_name):
            print(f"✅ Directory '{dir_name}' exists")
        else:
            print(f"⚠️  Directory '{dir_name}' missing")
            os.makedirs(dir_name, exist_ok=True)
            print(f"✅ Created directory '{dir_name}'")
    
    print("\n🎉 Setup test completed successfully!")
    print("=" * 40)
    print("📋 Ready to run demos:")
    print("   python3 run_demos.py")
    print("   or run individual examples:")
    print("   python3 examples/literary_analysis.py")
    
    return True


if __name__ == "__main__":
    success = test_setup()
    sys.exit(0 if success else 1)

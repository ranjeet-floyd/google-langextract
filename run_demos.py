"""
Main Demo Runner: Run all LangExtract demos or select specific ones.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.ollama_helper import check_ollama_running, print_system_info, get_recommended_model


def main():
    """Main demo runner with interactive menu."""
    
    print("🎯 LangExtract Demo Suite with Local Ollama")
    print("=" * 60)
    print("This demo showcases LangExtract's capabilities using local Ollama models.")
    print("No API keys required - everything runs locally!")
    print()
    
    # Check Ollama status
    if not check_ollama_running():
        print("❌ Ollama server is not running!")
        print("💡 Please start Ollama first:")
        print("   1. Run: ollama serve")
        print("   2. In another terminal, run: ollama pull llama3.2:3b")
        print("   3. Then restart this demo")
        return
    
    print_system_info()
    
    try:
        model = get_recommended_model()
        print(f"✅ Ready to use model: {model}")
    except RuntimeError as e:
        print(f"❌ {e}")
        print("💡 Try running: ollama pull llama3.2:3b")
        return
    
    print("\n📋 Available Demos:")
    print("-" * 30)
    print("1. Literary Analysis - Extract characters, emotions, and relationships")
    print("2. News Analysis - Extract entities and topics from news articles")
    print("3. Medical Demo - Extract medications and conditions (demo only)")
    print("4. Product Reviews - Analyze features and sentiments in reviews")
    print("5. Document Summary - Extract key points from business documents")
    print("6. Run All Demos")
    print("0. Exit")
    
    while True:
        print("\n" + "=" * 60)
        choice = input("Select a demo (0-6): ").strip()
        
        if choice == "0":
            print("👋 Goodbye!")
            break
        elif choice == "1":
            print("\n🎭 Running Literary Analysis Demo...")
            run_demo("literary_analysis.py")
        elif choice == "2":
            print("\n📰 Running News Analysis Demo...")
            run_demo("news_analysis.py")
        elif choice == "3":
            print("\n🏥 Running Medical Demo...")
            run_demo("medical_demo.py")
        elif choice == "4":
            print("\n📱 Running Product Reviews Demo...")
            run_demo("product_reviews.py")
        elif choice == "5":
            print("\n📄 Running Document Summary Demo...")
            run_demo("document_summarizer.py")
        elif choice == "6":
            print("\n🚀 Running All Demos...")
            demos = [
                ("literary_analysis.py", "Literary Analysis"),
                ("news_analysis.py", "News Analysis"),
                ("medical_demo.py", "Medical Demo"),
                ("product_reviews.py", "Product Reviews"),
                ("document_summarizer.py", "Document Summary")
            ]
            for demo_file, demo_name in demos:
                print(f"\n▶️  Running {demo_name}...")
                run_demo(demo_file)
                print(f"✅ {demo_name} completed!")
            
            print("\n🎉 All demos completed!")
            print("🌐 Check the outputs/ directory for visualizations!")
        else:
            print("❌ Invalid choice. Please select 0-6.")


def run_demo(demo_file):
    """Run a specific demo file."""
    demo_path = os.path.join("examples", demo_file)
    if os.path.exists(demo_path):
        try:
            # Import and run the demo
            sys.path.insert(0, "examples")
            module_name = demo_file[:-3]  # Remove .py extension
            
            if module_name == "literary_analysis":
                from literary_analysis import analyze_literary_text
                analyze_literary_text()
            elif module_name == "news_analysis":
                from news_analysis import analyze_news_article
                analyze_news_article()
            elif module_name == "medical_demo":
                from medical_demo import analyze_medical_text
                analyze_medical_text()
            elif module_name == "product_reviews":
                from product_reviews import analyze_product_reviews
                analyze_product_reviews()
            elif module_name == "document_summarizer":
                from document_summarizer import summarize_document
                summarize_document()
                
        except Exception as e:
            print(f"❌ Error running {demo_file}: {e}")
            import traceback
            traceback.print_exc()
        finally:
            # Clean up sys.path
            if "examples" in sys.path:
                sys.path.remove("examples")
    else:
        print(f"❌ Demo file not found: {demo_path}")


if __name__ == "__main__":
    main()

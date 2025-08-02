"""
Literary Analysis Demo: Extract characters, emotions, and relationships from literary text.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import langextract as lx
import textwrap
from utils.ollama_helper import get_recommended_model, check_ollama_running, print_system_info


def create_literary_examples():
    """Create example data for literary analysis."""
    return [
        lx.data.ExampleData(
            text="ROMEO. But soft! What light through yonder window breaks? It is the east, and Juliet is the sun.",
            extractions=[
                lx.data.Extraction(
                    extraction_class="character",
                    extraction_text="ROMEO",
                    attributes={"emotional_state": "wonder", "role": "protagonist"}
                ),
                lx.data.Extraction(
                    extraction_class="emotion",
                    extraction_text="But soft!",
                    attributes={"feeling": "gentle awe", "intensity": "mild"}
                ),
                lx.data.Extraction(
                    extraction_class="relationship",
                    extraction_text="Juliet is the sun",
                    attributes={"type": "metaphor", "subject": "Juliet", "comparison": "sun"}
                ),
            ]
        )
    ]


def analyze_literary_text():
    """Analyze a piece of literary text for characters, emotions, and relationships."""
    
    # Check if Ollama is running
    if not check_ollama_running():
        print("❌ Ollama server is not running. Please start it with: ollama serve")
        return
    
    print_system_info()
    
    try:
        model_name = get_recommended_model()
        print(f"\n🚀 Using model: {model_name}")
    except RuntimeError as e:
        print(f"❌ {e}")
        return
    
    # Define the extraction prompt
    prompt = textwrap.dedent("""\
        Extract characters, emotions, and relationships in order of appearance.
        Use exact text for extractions. Do not paraphrase or overlap entities.
        Provide meaningful attributes for each entity to add context.
        
        Guidelines:
        - Characters: Extract character names and speaker tags
        - Emotions: Extract emotional expressions, exclamations, and feeling words
        - Relationships: Extract metaphors, comparisons, and character interactions
        """)
    
    # Create examples
    examples = create_literary_examples()
    
    # Sample literary text to analyze (simplified for demo)
    input_text = textwrap.dedent("""\
        JULIET. O Romeo, Romeo, wherefore art thou Romeo?
        Deny thy father and refuse thy name!
        
        ROMEO. [Aside] Shall I hear more, or shall I speak at this?
        
        JULIET. 'Tis but thy name that is my enemy.
        What's in a name? That which we call a rose
        By any other word would smell as sweet.
        """)
    
    print("\n📖 Analyzing Literary Text:")
    print("-" * 50)
    print(input_text[:200] + "..." if len(input_text) > 200 else input_text)
    print("-" * 50)
    
    try:
        # Run the extraction with Ollama
        print("\n🔄 Running extraction...")
        result = lx.extract(
            text_or_documents=input_text,
            prompt_description=prompt,
            examples=examples,
            language_model_type=lx.inference.OllamaLanguageModel,
            language_model_params={
                "model": model_name, 
                "model_url": "http://localhost:11434",
                "timeout": 90  # Increase timeout to 90 seconds
            },
            temperature=0.3,
            format_type=lx.data.FormatType.JSON,
            fence_output=False,  # Turn off fence output for better performance
            extraction_passes=1,  # Single pass for faster processing
            max_char_buffer=1000
        )
        
        print("✅ Extraction completed!")
        
        # Display results
        print(f"\n📊 Found {len(result.extractions)} extractions:")
        print("-" * 40)
        
        for i, extraction in enumerate(result.extractions, 1):
            print(f"{i}. {extraction.extraction_class.upper()}: '{extraction.extraction_text}'")
            if extraction.attributes:
                for key, value in extraction.attributes.items():
                    print(f"   {key}: {value}")
            print()
        
        # Save results
        output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "outputs")
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, "literary_analysis_results.jsonl")
        lx.io.save_annotated_documents([result], output_name=output_file)
        print(f"💾 Results saved to: {output_file}")
        
        # Generate visualization
        print("\n🎨 Generating interactive visualization...")
        html_content = lx.visualize(output_file)
        html_file = os.path.join(output_dir, "literary_analysis_visualization.html")
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ Visualization saved to: {html_file}")
        print(f"🌐 Open {html_file} in your browser to explore the results!")
        
    except Exception as e:
        print(f"❌ Error during extraction: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    print("🎭 LangExtract Literary Analysis Demo")
    print("=" * 50)
    analyze_literary_text()

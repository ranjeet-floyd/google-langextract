"""
Product Review Analysis Demo: Extract product features, sentiments, and ratings.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import langextract as lx
import textwrap
from utils.ollama_helper import get_recommended_model, check_ollama_running, print_system_info


def create_review_examples():
    """Create example data for product review analysis."""
    return [
        lx.data.ExampleData(
            text="The camera quality is amazing and the battery life is excellent, but the screen is a bit small.",
            extractions=[
                lx.data.Extraction(
                    extraction_class="feature",
                    extraction_text="camera quality",
                    attributes={"category": "camera", "sentiment": "positive"}
                ),
                lx.data.Extraction(
                    extraction_class="opinion",
                    extraction_text="amazing",
                    attributes={"sentiment": "positive", "intensity": "high", "feature": "camera"}
                ),
                lx.data.Extraction(
                    extraction_class="feature",
                    extraction_text="battery life",
                    attributes={"category": "battery", "sentiment": "positive"}
                ),
                lx.data.Extraction(
                    extraction_class="opinion",
                    extraction_text="excellent",
                    attributes={"sentiment": "positive", "intensity": "high", "feature": "battery"}
                ),
                lx.data.Extraction(
                    extraction_class="feature",
                    extraction_text="screen",
                    attributes={"category": "display", "sentiment": "negative"}
                ),
                lx.data.Extraction(
                    extraction_class="opinion",
                    extraction_text="a bit small",
                    attributes={"sentiment": "negative", "intensity": "mild", "feature": "screen"}
                ),
            ]
        )
    ]


def analyze_product_reviews():
    """Analyze product reviews for features, sentiments, and opinions."""
    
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
        Extract product features and opinions from customer reviews.
        Focus on: product features, opinions/sentiments, ratings, and comparisons.
        Use exact text for extractions. Provide sentiment and context attributes.
        
        Entity types:
        - feature: Product aspects (camera, battery, screen, design, etc.)
        - opinion: Sentiment words and phrases about features
        - rating: Numerical ratings or qualitative assessments
        - comparison: Comparisons to other products or expectations
        - issue: Problems, bugs, or negative experiences
        - recommendation: Suggestions or advice to others
        """)
    
    # Create examples
    examples = create_review_examples()
    
    # Sample product reviews to analyze
    input_text = textwrap.dedent("""\
        I've been using this smartphone for 3 months now and overall I'm very satisfied. 
        The build quality is solid and feels premium in hand. The camera takes stunning photos 
        in daylight, but struggles a bit in low light conditions.
        
        Battery life easily lasts a full day of heavy usage, which is impressive. The fast charging 
        feature is a game-changer - goes from 0 to 80% in just 45 minutes.
        
        The display is crisp and vibrant with excellent color reproduction. However, the screen 
        is quite reflective outdoors, making it hard to see in bright sunlight.
        
        Software performance is smooth with no lag or crashes. The user interface is intuitive 
        and easy to navigate. I would definitely recommend this phone to anyone looking for 
        a reliable device under $500.
        
        My only complaints are the lack of wireless charging and the plastic back feels cheap 
        compared to glass backs on competitor phones. Overall rating: 4.5/5 stars.
        """)
    
    print("\n📱 Analyzing Product Reviews:")
    print("-" * 50)
    print(input_text[:400] + "..." if len(input_text) > 400 else input_text)
    print("-" * 50)
    
    try:
        # Run the extraction with Ollama
        print("\n🔄 Running extraction...")
        result = lx.extract(
            text_or_documents=input_text,
            prompt_description=prompt,
            examples=examples,
            language_model_type=lx.inference.OllamaLanguageModel,
            model_id=model_name,
            model_url="http://localhost:11434",
            temperature=0.3,
            format_type=lx.data.FormatType.JSON,
            fence_output=True,
            extraction_passes=2,
            max_char_buffer=1200
        )
        
        print("✅ Extraction completed!")
        
        # Group and display results by category
        extractions_by_type = {}
        for extraction in result.extractions:
            category = extraction.extraction_class
            if category not in extractions_by_type:
                extractions_by_type[category] = []
            extractions_by_type[category].append(extraction)
        
        print(f"\n📊 Found {len(result.extractions)} review elements:")
        print("-" * 60)
        
        # Display in logical order for reviews
        review_categories = ['feature', 'opinion', 'rating', 'issue', 'recommendation', 'comparison']
        
        for category in review_categories:
            if category in extractions_by_type:
                extractions = extractions_by_type[category]
                print(f"\n{category.upper()} ({len(extractions)} items):")
                for extraction in extractions:
                    print(f"  • '{extraction.extraction_text}'")
                    if extraction.attributes:
                        for key, value in extraction.attributes.items():
                            print(f"    {key}: {value}")
        
        # Display any other categories
        for category, extractions in extractions_by_type.items():
            if category not in review_categories:
                print(f"\n{category.upper()} ({len(extractions)} items):")
                for extraction in extractions:
                    print(f"  • '{extraction.extraction_text}'")
                    if extraction.attributes:
                        for key, value in extraction.attributes.items():
                            print(f"    {key}: {value}")
        
        # Sentiment summary
        positive_count = sum(1 for ext in result.extractions 
                           if ext.attributes and ext.attributes.get('sentiment') == 'positive')
        negative_count = sum(1 for ext in result.extractions 
                           if ext.attributes and ext.attributes.get('sentiment') == 'negative')
        
        print(f"\n📈 Sentiment Summary:")
        print(f"  Positive mentions: {positive_count}")
        print(f"  Negative mentions: {negative_count}")
        print(f"  Sentiment ratio: {positive_count/(positive_count+negative_count)*100:.1f}% positive" 
              if positive_count + negative_count > 0 else "  No sentiment data")
        
        # Save results
        os.makedirs("outputs", exist_ok=True)
        output_file = "outputs/product_reviews_results.jsonl"
        lx.io.save_annotated_documents([result], output_name=output_file)
        print(f"\n💾 Results saved to: {output_file}")
        
        # Generate visualization
        print("\n🎨 Generating interactive visualization...")
        html_content = lx.visualize(output_file)
        html_file = "outputs/product_reviews_visualization.html"
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ Visualization saved to: {html_file}")
        print(f"🌐 Open {html_file} in your browser to explore the results!")
        
    except Exception as e:
        print(f"❌ Error during extraction: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    print("📱 LangExtract Product Review Analysis Demo")
    print("=" * 50)
    analyze_product_reviews()

"""
News Analysis Demo: Extract entities, topics, and sentiment from news articles.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import langextract as lx
import textwrap
from utils.ollama_helper import get_recommended_model, check_ollama_running, print_system_info


def create_news_examples():
    """Create example data for news analysis."""
    return [
        lx.data.ExampleData(
            text="Apple Inc. announced today that CEO Tim Cook will speak at the annual technology conference in San Francisco next month.",
            extractions=[
                lx.data.Extraction(
                    extraction_class="organization",
                    extraction_text="Apple Inc.",
                    attributes={"type": "company", "industry": "technology"}
                ),
                lx.data.Extraction(
                    extraction_class="person",
                    extraction_text="Tim Cook",
                    attributes={"role": "CEO", "company": "Apple"}
                ),
                lx.data.Extraction(
                    extraction_class="event",
                    extraction_text="annual technology conference",
                    attributes={"type": "conference", "frequency": "annual"}
                ),
                lx.data.Extraction(
                    extraction_class="location",
                    extraction_text="San Francisco",
                    attributes={"type": "city", "country": "USA"}
                ),
                lx.data.Extraction(
                    extraction_class="time",
                    extraction_text="next month",
                    attributes={"type": "future", "specificity": "approximate"}
                ),
            ]
        )
    ]


def analyze_news_article():
    """Analyze a news article for entities, topics, and sentiment."""
    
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
        Extract key entities and information from news articles.
        Focus on: organizations, people, events, locations, times, and topics.
        Use exact text for extractions. Provide relevant attributes for context.
        
        Entity types:
        - organization: Companies, institutions, government bodies
        - person: Names of individuals and their roles
        - event: Conferences, meetings, announcements, incidents
        - location: Cities, countries, venues, addresses
        - time: Dates, times, durations, time periods
        - topic: Main subjects, themes, categories
        """)
    
    # Create examples
    examples = create_news_examples()
    
    # Sample news article to analyze
    input_text = textwrap.dedent("""\
        WASHINGTON - The Federal Reserve announced Wednesday that it will raise interest rates by 0.25 percentage points, 
        marking the fourth consecutive increase this year. Fed Chairman Jerome Powell stated during a press conference 
        that the decision was unanimous among board members.
        
        The central bank cited ongoing concerns about inflation, which reached 6.2% last month according to the Bureau 
        of Labor Statistics. Powell emphasized that the Fed remains committed to bringing inflation back to its 2% target.
        
        Wall Street reacted positively to the news, with the Dow Jones Industrial Average rising 1.3% in after-hours trading. 
        Technology stocks, particularly those of major companies like Microsoft and Google, showed strong gains.
        
        Economic analysts at Goldman Sachs predict that these rate hikes will help cool the overheated housing market, 
        which has seen median home prices increase by 15% over the past year in major metropolitan areas including 
        New York, Los Angeles, and Chicago.
        """)
    
    print("\n📰 Analyzing News Article:")
    print("-" * 50)
    print(input_text[:300] + "..." if len(input_text) > 300 else input_text)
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
        
        print(f"\n📊 Found {len(result.extractions)} extractions across {len(extractions_by_type)} categories:")
        print("-" * 60)
        
        for category, extractions in sorted(extractions_by_type.items()):
            print(f"\n{category.upper()} ({len(extractions)} items):")
            for extraction in extractions:
                print(f"  • '{extraction.extraction_text}'")
                if extraction.attributes:
                    for key, value in extraction.attributes.items():
                        print(f"    {key}: {value}")
        
        # Save results
        os.makedirs("outputs", exist_ok=True)
        output_file = "outputs/news_analysis_results.jsonl"
        lx.io.save_annotated_documents([result], output_name=output_file)
        print(f"\n💾 Results saved to: {output_file}")
        
        # Generate visualization
        print("\n🎨 Generating interactive visualization...")
        html_content = lx.visualize(output_file)
        html_file = "outputs/news_analysis_visualization.html"
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ Visualization saved to: {html_file}")
        print(f"🌐 Open {html_file} in your browser to explore the results!")
        
    except Exception as e:
        print(f"❌ Error during extraction: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    print("📰 LangExtract News Analysis Demo")
    print("=" * 50)
    analyze_news_article()

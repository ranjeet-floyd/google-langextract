"""
Document Summarization Demo: Extract key points, themes, and insights from documents.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import langextract as lx
import textwrap
from utils.ollama_helper import get_recommended_model, check_ollama_running, print_system_info


def create_summarization_examples():
    """Create example data for document summarization."""
    return [
        lx.data.ExampleData(
            text="The quarterly report shows revenue increased by 15% compared to last year, driven primarily by strong sales in the mobile division. However, costs also rose due to increased marketing spend.",
            extractions=[
                lx.data.Extraction(
                    extraction_class="key_metric",
                    extraction_text="revenue increased by 15%",
                    attributes={"type": "financial", "trend": "positive", "timeframe": "quarterly"}
                ),
                lx.data.Extraction(
                    extraction_class="driver",
                    extraction_text="strong sales in the mobile division",
                    attributes={"impact": "positive", "department": "mobile"}
                ),
                lx.data.Extraction(
                    extraction_class="concern",
                    extraction_text="costs also rose due to increased marketing spend",
                    attributes={"impact": "negative", "category": "expenses"}
                ),
            ]
        )
    ]


def summarize_document():
    """Extract key points and themes from a document."""
    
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
        Extract key information and insights from business documents.
        Focus on: key metrics, trends, drivers, concerns, decisions, and recommendations.
        Use exact text for extractions. Provide context and impact attributes.
        
        Entity types:
        - key_metric: Important numbers, percentages, measurements
        - trend: Patterns, changes over time, growth/decline
        - driver: Factors causing positive outcomes
        - concern: Issues, problems, risks, negative factors
        - decision: Choices made, actions taken, policies
        - recommendation: Suggestions, advice, proposed actions
        - theme: Main topics, recurring subjects
        """)
    
    # Create examples
    examples = create_summarization_examples()
    
    # Sample document to summarize
    input_text = textwrap.dedent("""\
        Executive Summary: Q3 2024 Performance Review
        
        Our organization achieved significant milestones in the third quarter of 2024. 
        Total revenue reached $12.3 million, representing a 22% increase compared to Q3 2023. 
        This growth was primarily driven by the successful launch of our new AI-powered analytics 
        platform, which generated $3.2 million in sales within its first month.
        
        Customer satisfaction scores improved to 4.7/5.0, up from 4.2/5.0 in the previous quarter. 
        This improvement reflects our investment in customer support infrastructure and the hiring 
        of 15 additional support specialists.
        
        However, we face several challenges moving forward. Operating expenses increased by 18% 
        due to higher personnel costs and increased cloud infrastructure spending. Additionally, 
        our main competitor launched a competing product that could impact our market share in Q4.
        
        Key Recommendations:
        1. Continue investing in product development to maintain competitive advantage
        2. Optimize cloud infrastructure costs through better resource management
        3. Expand marketing efforts in emerging markets where competition is limited
        4. Consider strategic partnerships to accelerate growth in enterprise segment
        
        Looking ahead to Q4, we project continued growth but at a slower pace due to seasonal 
        factors and increased competition. We remain confident in our long-term strategy and 
        expect to achieve our annual revenue target of $45 million.
        """)
    
    print("\n📄 Summarizing Business Document:")
    print("-" * 50)
    print(input_text[:500] + "..." if len(input_text) > 500 else input_text)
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
            max_char_buffer=1500
        )
        
        print("✅ Extraction completed!")
        
        # Group and display results by category
        extractions_by_type = {}
        for extraction in result.extractions:
            category = extraction.extraction_class
            if category not in extractions_by_type:
                extractions_by_type[category] = []
            extractions_by_type[category].append(extraction)
        
        print(f"\n📊 Document Summary ({len(result.extractions)} key elements):")
        print("=" * 70)
        
        # Display in logical order for business documents
        summary_categories = ['key_metric', 'trend', 'driver', 'concern', 'decision', 'recommendation', 'theme']
        
        for category in summary_categories:
            if category in extractions_by_type:
                extractions = extractions_by_type[category]
                print(f"\n{category.replace('_', ' ').upper()} ({len(extractions)} items):")
                print("-" * 30)
                for extraction in extractions:
                    print(f"• {extraction.extraction_text}")
                    if extraction.attributes:
                        attrs = [f"{k}: {v}" for k, v in extraction.attributes.items()]
                        print(f"  ({', '.join(attrs)})")
        
        # Display any other categories
        for category, extractions in extractions_by_type.items():
            if category not in summary_categories:
                print(f"\n{category.replace('_', ' ').upper()} ({len(extractions)} items):")
                print("-" * 30)
                for extraction in extractions:
                    print(f"• {extraction.extraction_text}")
                    if extraction.attributes:
                        attrs = [f"{k}: {v}" for k, v in extraction.attributes.items()]
                        print(f"  ({', '.join(attrs)})")
        
        # Create a high-level summary
        print(f"\n📋 EXECUTIVE INSIGHTS:")
        print("=" * 40)
        
        metrics = extractions_by_type.get('key_metric', [])
        if metrics:
            print(f"Key Performance Indicators: {len(metrics)} metrics tracked")
        
        concerns = extractions_by_type.get('concern', [])
        drivers = extractions_by_type.get('driver', [])
        print(f"Outlook: {len(drivers)} positive drivers, {len(concerns)} areas of concern")
        
        recommendations = extractions_by_type.get('recommendation', [])
        if recommendations:
            print(f"Action Items: {len(recommendations)} recommendations provided")
        
        # Save results
        os.makedirs("outputs", exist_ok=True)
        output_file = "outputs/document_summary_results.jsonl"
        lx.io.save_annotated_documents([result], output_name=output_file)
        print(f"\n💾 Results saved to: {output_file}")
        
        # Generate visualization
        print("\n🎨 Generating interactive visualization...")
        html_content = lx.visualize(output_file)
        html_file = "outputs/document_summary_visualization.html"
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ Visualization saved to: {html_file}")
        print(f"🌐 Open {html_file} in your browser to explore the results!")
        
    except Exception as e:
        print(f"❌ Error during extraction: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    print("📄 LangExtract Document Summarization Demo")
    print("=" * 50)
    summarize_document()

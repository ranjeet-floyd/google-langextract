"""
Medical Information Demo: Extract medications, dosages, and medical entities.
*** FOR DEMONSTRATION PURPOSES ONLY - NOT FOR MEDICAL USE ***
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import langextract as lx
import textwrap
from utils.ollama_helper import get_recommended_model, check_ollama_running, print_system_info


def create_medical_examples():
    """Create example data for medical information extraction."""
    return [
        lx.data.ExampleData(
            text="Patient was prescribed Lisinopril 10mg once daily for hypertension.",
            extractions=[
                lx.data.Extraction(
                    extraction_class="medication",
                    extraction_text="Lisinopril",
                    attributes={"type": "ACE inhibitor", "generic_name": "lisinopril"}
                ),
                lx.data.Extraction(
                    extraction_class="dosage",
                    extraction_text="10mg",
                    attributes={"amount": "10", "unit": "mg"}
                ),
                lx.data.Extraction(
                    extraction_class="frequency",
                    extraction_text="once daily",
                    attributes={"frequency": "daily", "times_per_day": "1"}
                ),
                lx.data.Extraction(
                    extraction_class="condition",
                    extraction_text="hypertension",
                    attributes={"type": "cardiovascular", "severity": "not_specified"}
                ),
            ]
        )
    ]


def analyze_medical_text():
    """Analyze medical text for medications, dosages, and conditions."""
    
    print("⚠️  MEDICAL DISCLAIMER:")
    print("This is a demonstration of LangExtract's capabilities only.")
    print("This tool is NOT intended for medical diagnosis or treatment.")
    print("Do not use for actual medical advice or clinical decisions.")
    print("-" * 60)
    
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
        Extract medical information from clinical text.
        Focus on: medications, dosages, frequencies, conditions, and procedures.
        Use exact text for extractions. Provide relevant medical attributes.
        
        Entity types:
        - medication: Drug names (generic or brand)
        - dosage: Amounts and units (mg, ml, tablets, etc.)
        - frequency: How often medication is taken
        - condition: Medical conditions, symptoms, diagnoses
        - procedure: Medical procedures, tests, treatments
        - route: How medication is administered (oral, IV, etc.)
        """)
    
    # Create examples
    examples = create_medical_examples()
    
    # Sample medical text to analyze (fictional)
    input_text = textwrap.dedent("""\
        Patient presents with chest pain and shortness of breath. ECG shows ST elevation.
        Administered aspirin 325mg chewable immediately. Started IV line and gave 
        nitroglycerin 0.4mg sublingual every 5 minutes for pain relief.
        
        Patient has history of diabetes mellitus type 2, currently taking metformin 500mg 
        twice daily with meals. Blood pressure elevated at 160/95 mmHg.
        
        Recommended cardiac catheterization to evaluate for coronary artery disease.
        Started heparin 5000 units IV bolus followed by continuous infusion at 1000 units/hour.
        
        Discharge medications:
        1. Clopidogrel 75mg once daily
        2. Metoprolol 25mg twice daily
        3. Atorvastatin 40mg at bedtime
        4. Continue metformin as previously prescribed
        """)
    
    print("\n🏥 Analyzing Medical Text (Demo):")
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
            temperature=0.2,  # Lower temperature for medical precision
            format_type=lx.data.FormatType.JSON,
            fence_output=True,
            extraction_passes=3,  # More passes for medical accuracy
            max_char_buffer=1000
        )
        
        print("✅ Extraction completed!")
        
        # Group and display results by category
        extractions_by_type = {}
        for extraction in result.extractions:
            category = extraction.extraction_class
            if category not in extractions_by_type:
                extractions_by_type[category] = []
            extractions_by_type[category].append(extraction)
        
        print(f"\n📊 Found {len(result.extractions)} medical extractions:")
        print("-" * 60)
        
        # Display in logical order
        medical_categories = ['condition', 'medication', 'dosage', 'frequency', 'route', 'procedure']
        
        for category in medical_categories:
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
            if category not in medical_categories:
                print(f"\n{category.upper()} ({len(extractions)} items):")
                for extraction in extractions:
                    print(f"  • '{extraction.extraction_text}'")
                    if extraction.attributes:
                        for key, value in extraction.attributes.items():
                            print(f"    {key}: {value}")
        
        # Save results
        os.makedirs("outputs", exist_ok=True)
        output_file = "outputs/medical_demo_results.jsonl"
        lx.io.save_annotated_documents([result], output_name=output_file)
        print(f"\n💾 Results saved to: {output_file}")
        
        # Generate visualization
        print("\n🎨 Generating interactive visualization...")
        html_content = lx.visualize(output_file)
        html_file = "outputs/medical_demo_visualization.html"
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ Visualization saved to: {html_file}")
        print(f"🌐 Open {html_file} in your browser to explore the results!")
        
        print("\n⚠️  Remember: This is for demonstration only!")
        
    except Exception as e:
        print(f"❌ Error during extraction: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    print("🏥 LangExtract Medical Information Demo")
    print("=" * 50)
    analyze_medical_text()

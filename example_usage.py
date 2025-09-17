#!/usr/bin/env python3
"""
Example usage of the summarization package
"""

from summarization_package import (
    initialize_models,
    quick_summarize,
    summarize_and_evaluate,
    compare_summaries,
    set_data,
    get_data,
    get_latest_summary
)

def example_basic_usage():
    """Basic summarization example"""
    print("=== BASIC USAGE EXAMPLE ===")
    
    # Initialize models (do this once)
    print("Initializing models...")
    initialize_models()
    
    # Sample text
    text = """
    Artificial intelligence (AI) has rapidly evolved from a theoretical concept 
    to a practical technology that impacts nearly every aspect of modern life. 
    From recommendation systems on streaming platforms to autonomous vehicles, 
    AI applications are becoming increasingly sophisticated and widespread. 
    Machine learning, a subset of AI, enables computers to learn and improve 
    from experience without being explicitly programmed. Deep learning, which 
    uses neural networks with multiple layers, has been particularly successful 
    in tasks such as image recognition, natural language processing, and 
    game playing. However, the rapid advancement of AI also raises important 
    ethical and societal questions about job displacement, privacy, bias, 
    and the need for responsible AI development.
    """
    
    # Quick summarization
    summary = quick_summarize(text, style="general", length="medium")
    print(f"\nQuick Summary:\n{summary}")
    
    return summary

def example_full_evaluation():
    """Example with full evaluation pipeline"""
    print("\n=== FULL EVALUATION EXAMPLE ===")
    
    text = """
    Climate change represents one of the most pressing challenges of our time, 
    with far-reaching consequences for ecosystems, human societies, and the 
    global economy. Rising global temperatures, primarily driven by greenhouse 
    gas emissions from human activities, are causing widespread environmental 
    changes including melting ice caps, rising sea levels, and more frequent 
    extreme weather events. The scientific consensus is clear that immediate 
    and sustained action is required to mitigate these effects. Solutions 
    include transitioning to renewable energy sources, improving energy 
    efficiency, protecting and restoring forests, and developing new 
    technologies for carbon capture and storage.
    """
    
    # Create a reference summary for evaluation
    reference = """
    Climate change is a critical global challenge caused by human greenhouse 
    gas emissions, leading to environmental changes and extreme weather. 
    Scientists agree urgent action is needed, including renewable energy 
    transition and carbon capture technologies.
    """
    
    # Full evaluation
    result = summarize_and_evaluate(
        text=text,
        reference_summary=reference,
        style="conversational",
        length="medium"
    )
    
    return result

def example_json_handling():
    """Example of JSON data handling"""
    print("\n=== JSON HANDLING EXAMPLE ===")
    
    # Example: simulate saving summary results
    sample_data = {
        "name": "climate_summary",
        "summary": "Climate change requires urgent action through renewable energy and technology.",
        "perplexity": 45.2,
        "final_score": 0.78,
        "metrics": {
            "rouge": {"rouge1": 0.65, "rouge2": 0.45},
            "bleu": {"bleu": 0.42},
            "flesch_reading_ease": 65.5
        }
    }
    
    # Save to JSON
    get_data(sample_data, "example_results.json")
    print("Sample data saved to example_results.json")
    
    # Retrieve latest
    latest = get_latest_summary("example_results.json")
    if latest:
        print(f"Latest summary name: {latest['name']}")
        print(f"Latest summary score: {latest['final_score']}")

def example_comparison():
    """Example of comparing multiple summaries"""
    print("\n=== SUMMARY COMPARISON EXAMPLE ===")
    
    # Sample text
    text = """
    The Internet of Things (IoT) refers to the network of physical devices 
    embedded with sensors, software, and connectivity that enables them to 
    collect and exchange data. This technology has applications across 
    industries including healthcare, agriculture, manufacturing, and smart 
    cities. IoT devices can monitor patient health, optimize crop irrigation, 
    track inventory, and manage urban infrastructure. However, the proliferation 
    of IoT devices also raises concerns about data security, privacy, and 
    the potential for cyber attacks on critical infrastructure.
    """
    
    # Generate multiple summaries with different styles
    summaries = {}
    styles = ["general", "conversational", "narrative", "bullet"]
    
    print("Generating summaries with different styles...")
    for style in styles:
        summary = quick_summarize(text, style=style, length="medium")
        summaries[f"{style.capitalize()} Style"] = summary
        print(f"\n{style.capitalize()} Summary: {summary}")
    
    # Compare summaries (without metrics for this example)
    print("\nComparing summaries...")
    results = compare_summaries(summaries, output_file="comparison_results.json")
    
    return results

def example_json_extraction():
    """Example of extracting from structured JSON"""
    print("\n=== JSON EXTRACTION EXAMPLE ===")
    
    # Create a sample JSON file that matches the expected structure
    import json
    
    sample_json = {
        "history": [
            {
                "model_output": {
                    "memory": "Analyzing hotel data from booking sites",
                    "thinking": "Need to find the best luxury hotels",
                    "next_goal": "Compare ratings and locations",
                    "action": [
                        {
                            "extract_content": {
                                "details": [
                                    {
                                        "name": "Grand Hotel Paradise",
                                        "rating": 9.6,
                                        "location": "City Center",
                                        "features": ["Spa", "Pool", "Beach Access"]
                                    },
                                    {
                                        "name": "Luxury Resort Marina",
                                        "rating": 9.4,
                                        "location": "Marina District",
                                        "features": ["Marina View", "Fine Dining", "Golf Course"]
                                    }
                                ]
                            }
                        }
                    ]
                }
            }
        ]
    }
    
    # Save sample JSON
    with open("sample_hotels.json", "w") as f:
        json.dump(sample_json, f, indent=2)
    
    # Extract and process
    extracted_text = set_data("sample_hotels.json")
    print(f"Extracted text: {extracted_text}")
    
    if not extracted_text.startswith("Error:"):
        # Summarize the extracted content - now gets 4 summaries
        summaries = quick_summarize(extracted_text, length="short")
        print(f"\nSummaries of extracted data:")
        for style_name, summary in summaries.items():
            print(f"{style_name}: {summary}")
        
        # Or get single summary
        single_summary = quick_summarize_single(extracted_text, style="bullet", length="short")
        print(f"\nSingle bullet summary: {single_summary}")

def main():
    """Run all examples"""
    print("Summarization Package - Examples\n")
    
    try:
        # Basic usage
        example_basic_usage()
        
        # Full evaluation
        example_full_evaluation()
        
        # JSON handling
        example_json_handling()
        
        # Summary comparison
        example_comparison()
        
        # JSON extraction
        example_json_extraction()
        
        print("\n=== ALL EXAMPLES COMPLETED ===")
        
    except Exception as e:
        print(f"Error running examples: {e}")
        print("Make sure you have installed all required dependencies:")
        print("pip install -r requirements.txt")

if __name__ == "__main__":
    main()
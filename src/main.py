"""Main entry point - runs all three parts."""
import sys
import os

# Add paths
sys.path.insert(0, './src')
sys.path.insert(0, './data')

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

from utils import load_csv, save_results
from part_a import CustomerIsolatedTagger, demonstrate_customer_isolation
from part_b import SentimentPromptIterator, demonstrate_prompt_evaluation
from part_c import SimpleRAG, demonstrate_rag_system, provide_improvement_strategies
from kb_articles import KB_ARTICLES

def main():
    """Run all parts of assignment."""
    
    print("\n" + "="*70)
    print("HIVER AI INTERN ASSIGNMENT - COMPLETE SOLUTION")
    print("="*70)
    
    # PART A
    print("\n\n" + "█"*70)
    print("█ PART A: EMAIL TAGGING WITH CUSTOMER ISOLATION")
    print("█"*70)
    
    try:
        # Load data
        emails = load_csv('data/emails_small.csv')
        
        if not emails:
            print("✗ No emails loaded. Check data/emails_small.csv exists.")
            return
        
        # Train
        tagger = CustomerIsolatedTagger()
        tagger.train(emails)
        
        # Predict
        results_a = tagger.predict_batch(emails)
        metrics_a = tagger.evaluate(results_a)
        
        print(f"\nResults: {metrics_a['overall_accuracy']*100:.1f}% accuracy")
        print(f"Correct: {metrics_a['correct']}/{metrics_a['total']}")
        
        # Save results
        save_results(results_a, 'output/part_a_results.csv')
        
        # Show customer isolation
        demonstrate_customer_isolation()
        
    except Exception as e:
        print(f"✗ Error in Part A: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # PART B
    print("\n\n" + "█"*70)
    print("█ PART B: SENTIMENT ANALYSIS PROMPT EVALUATION")
    print("█"*70)
    
    try:
        evaluator = SentimentPromptIterator()
        comparisons = demonstrate_prompt_evaluation()
        
    except Exception as e:
        print(f"✗ Error in Part B: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # PART C
    print("\n\n" + "█"*70)
    print("█ PART C: MINI-RAG KNOWLEDGE BASE SYSTEM")
    print("█"*70)
    
    try:
        rag = demonstrate_rag_system()
        provide_improvement_strategies()
        
    except Exception as e:
        print(f"✗ Error in Part C: {e}")
        import traceback
        traceback.print_exc()
        return
    
    print("\n" + "="*70)
    print("✓ ASSIGNMENT COMPLETE!")
    print("="*70)
    
    print("""
SUMMARY:
--------
Part A: Customer-isolated tagging system working ✓
  - Pattern-based classifier with anti-pattern guardrails
  - Customer isolation prevents cross-customer tag leakage
  - Results saved to: output/part_a_results.csv

Part B: Sentiment analysis prompt evaluation ✓
  - V1 (basic) vs V2 (contextual) vs V3 (detailed) prompts
  - Rule-based analyzer simulating LLM
  - Best prompt selected based on accuracy

Part C: Mini-RAG knowledge base system ✓
  - Keyword-based retrieval using Jaccard similarity
  - 5 improvement strategies documented
  - Failure case debugging demonstrated

See notebooks/analysis.ipynb for detailed analysis.
    """)

if __name__ == "__main__":
    main()
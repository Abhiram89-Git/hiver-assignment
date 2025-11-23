"""Unit tests for Part B."""
import sys
sys.path.insert(0, '../src')

from part_b import SentimentPromptIterator
from utils import Email

def test_sentiment_classification():
    """Test basic sentiment classification."""
    evaluator = SentimentPromptIterator()
    
    # Positive email
    pos_email = Email(1, "CUST_A", "Thank you!", "Really appreciate the quick fix", None)
    pos_result = evaluator.analyze_sentiment_rule_based(pos_email, 'v1_basic')
    
    assert pos_result['sentiment'] == 'positive', "Should classify thank you as positive"
    assert pos_result['confidence'] > 0.5, "Should have good confidence"
    
    print(f"✓ Positive classification: {pos_result['sentiment']} (conf: {pos_result['confidence']})")

def test_negative_sentiment():
    """Test negative sentiment detection."""
    evaluator = SentimentPromptIterator()
    
    neg_email = Email(1, "CUST_A", "SYSTEM DOWN!", "Nothing working! Urgent!", None)
    neg_result = evaluator.analyze_sentiment_rule_based(neg_email, 'v1_basic')
    
    assert neg_result['sentiment'] == 'negative', "Should classify urgent issues as negative"
    
    print(f"✓ Negative classification: {neg_result['sentiment']} (conf: {neg_result['confidence']})")

def test_prompt_versions_differ():
    """Test that different prompts produce consistent results."""
    evaluator = SentimentPromptIterator()
    email = evaluator.test_emails[5]  # Thank you email
    
    v1 = evaluator.analyze_sentiment_rule_based(email, 'v1_basic')
    v2 = evaluator.analyze_sentiment_rule_based(email, 'v2_contextual')
    
    # Both should classify positive but v2 should have better reasoning
    assert v1['sentiment'] == 'positive', "V1 should be positive"
    assert v2['sentiment'] == 'positive', "V2 should be positive"
    
    print(f"✓ V1 reasoning: {v1['reasoning']}")
    print(f"✓ V2 reasoning: {v2['reasoning']}")

if __name__ == "__main__":
    test_sentiment_classification()
    test_negative_sentiment()
    test_prompt_versions_differ()
    print("\n✓ All Part B tests passed!")
"""Unit tests for Part A."""
import sys
sys.path.insert(0, '../src')

from part_a import CustomerIsolatedTagger
from utils import Email

def test_customer_isolation():
    """Test that tags don't leak between customers."""
    tagger = CustomerIsolatedTagger()
    
    # Train on CUST_A with tag 'access_issue'
    emails_a = [Email(1, "CUST_A", "Cannot access", "Permission denied", "access_issue")]
    
    # Train on CUST_B with tag 'billing'
    emails_b = [Email(2, "CUST_B", "Wrong charge", "Invoice incorrect", "billing")]
    
    tagger.train(emails_a + emails_b)
    
    # CUST_B should NOT have 'access_issue' tag
    assert 'access_issue' not in tagger.customer_models['CUST_B'], "Tag leaked!"
    assert 'billing' not in tagger.customer_models['CUST_A'], "Tag leaked!"
    
    print("✓ test_customer_isolation passed")

def test_prediction_with_confidence():
    """Test that predictions include confidence scores."""
    tagger = CustomerIsolatedTagger()
    
    emails = [
        Email(1, "CUST_A", "Cannot access mailbox", "Getting permission denied error", "access_issue"),
    ]
    
    tagger.train(emails)
    
    test_email = Email(2, "CUST_A", "Access problem", "Permission denied", None)
    pred_tag, conf, reason = tagger.predict(test_email)
    
    assert pred_tag == "access_issue", f"Expected access_issue, got {pred_tag}"
    assert 0 <= conf <= 1.0, f"Confidence should be 0-1, got {conf}"
    
    print(f"✓ test_prediction_with_confidence passed (conf: {conf})")

if __name__ == "__main__":
    test_customer_isolation()
    test_prediction_with_confidence()
    print("\n✓ All tests passed!")
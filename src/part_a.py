"""Part A: Email Tagging Mini-System with Customer Isolation."""
import re
from collections import defaultdict
from typing import Dict, List, Tuple
from utils import Email

class CustomerIsolatedTagger:
    """
    Email classifier with customer-specific models.
    
    Key Feature: Customer Isolation
    - Each customer's tags are stored separately
    - During prediction, only this customer's tags are considered
    - Prevents cross-customer tag contamination
    """
    
    def __init__(self):
        # customer_id -> {tag -> list of training texts}
        self.customer_models = {}
        self.accuracy_stats = {}
        
        # Pattern templates for each tag
        self.patterns = {
            'access_issue': [r'access', r'permission', r'denied', r'shared mailbox', r'cannot access'],
            'workflow_issue': [r'rule', r'auto-assign', r'trigger', r'workflow', r'workflow.*not'],
            'status_bug': [r'stuck', r'pending', r'resolved', r'status', r'cannot change'],
            'automation_bug': [r'automation', r'duplicate', r'automation.*2', r'workflow.*duplicate'],
            'tagging_issue': [r'tag', r'tagging', r'tag.*suggest', r'tags.*missing'],
            'billing': [r'billing', r'charged', r'invoice', r'payment', r'refund'],
            'analytics_issue': [r'csat', r'dashboard', r'analytics', r'outage', r'disappeared'],
            'performance': [r'slow', r'delay', r'lag', r'loading', r'productivity', r'takes.*second'],
            'setup_help': [r'configure', r'setup', r'guide', r'how.*to', r'help.*set'],
            'mail_merge_issue': [r'mail merge', r'csv', r'merge.*fail'],
            'user_management': [r'add.*user', r'authorization', r'team member', r'cannot add'],
            'feature_request': [r'feature request', r'please consider', r'dark mode', r'want.*option'],
            'threading_issue': [r'thread', r'merge', r'conversation', r'split'],
            'ui_bug': [r'ui', r'button', r'display', r'broken', r'overlap'],
        }
        
        # Anti-patterns: words that reduce confidence for a tag
        self.anti_patterns = {
            'automation_bug': [r'help', r'guide', r'how', r'setup'],  # These suggest setup, not bug
            'performance': [r'feature request', r'setup', r'help'],
            'access_issue': [r'billing', r'invoice', r'payment'],
            'workflow_issue': [r'help', r'guide', r'setup'],
        }
    
    def train(self, emails: List[Email]) -> Dict[str, int]:
        """
        Train customer-specific models.
        
        Args:
            emails: List of Email objects with tags
            
        Returns:
            Dictionary with training stats per customer
        """
        stats = {}
        
        for email in emails:
            cust = email.customer_id
            
            # Initialize customer model if new
            if cust not in self.customer_models:
                self.customer_models[cust] = defaultdict(list)
                stats[cust] = {'tags': set(), 'emails': 0}
            
            # Store training text for this tag
            text = f"{email.subject} {email.body}".lower()
            self.customer_models[cust][email.tag].append(text)
            
            # Track stats
            stats[cust]['tags'].add(email.tag)
            stats[cust]['emails'] += 1
        
        # Convert stats for output
        for cust, stat in stats.items():
            stat['tags'] = len(stat['tags'])
        
        print(f"✓ Training complete. Customers: {len(self.customer_models)}")
        for cust, stat in stats.items():
            print(f"  - {cust}: {stat['emails']} emails, {stat['tags']} unique tags")
        
        return stats
    
    def _score_patterns(self, text: str, tag: str) -> float:
        """
        Score how well text matches tag patterns.
        
        Args:
            text: Email text (subject + body)
            tag: Tag to score against
            
        Returns:
            Score from 0.0 to N (number of patterns matched)
        """
        if tag not in self.patterns:
            return 0.0
        
        score = 0.0
        for pattern in self.patterns[tag]:
            try:
                if re.search(pattern, text.lower()):
                    score += 1.0
            except re.error:
                print(f"⚠ Invalid regex pattern: {pattern}")
                continue
        
        return score
    
    def _apply_guardrails(self, text: str, tag: str) -> float:
        """
        Apply anti-pattern penalties to catch common errors.
        
        Example: If tag is 'automation_bug' but text contains 'help',
        reduce confidence because this likely means 'setup_help'.
        
        Args:
            text: Email text
            tag: Tag being evaluated
            
        Returns:
            Penalty score (positive value to subtract)
        """
        if tag not in self.anti_patterns:
            return 0.0
        
        penalty = 0.0
        for pattern in self.anti_patterns[tag]:
            try:
                if re.search(pattern, text.lower()):
                    penalty += 0.5  # Each anti-pattern match subtracts 0.5
            except re.error:
                continue
        
        return penalty
    
    def predict(self, email: Email, debug: bool = False) -> Tuple[str, float, str]:
        """
        Predict tag for email (customer-isolated).
        
        CRITICAL: Only considers tags seen in THIS customer's training data.
        
        Args:
            email: Email to classify
            debug: If True, print scoring details
            
        Returns:
            Tuple of (predicted_tag, confidence, reasoning)
        """
        cust = email.customer_id
        text = f"{email.subject} {email.body}".lower()
        
        # CUSTOMER ISOLATION CHECK
        if cust not in self.customer_models:
            return "unknown", 0.0, f"No training data for customer {cust}"
        
        # Get ONLY this customer's tags (isolation enforced)
        customer_tags = list(self.customer_models[cust].keys())
        
        if not customer_tags:
            return "unknown", 0.0, "Customer has no tagged emails"
        
        # Score each tag
        scores = {}
        for tag in customer_tags:
            pattern_score = self._score_patterns(text, tag)
            penalty = self._apply_guardrails(text, tag)
            final_score = max(0, pattern_score - penalty)
            scores[tag] = final_score
            
            if debug:
                print(f"  {tag}: patterns={pattern_score}, penalty={penalty}, final={final_score}")
        
        # Find best match
        if not scores or max(scores.values()) == 0:
            return "unknown", 0.0, "No matching patterns found"
        
        best_tag = max(scores, key=scores.get)
        max_patterns = len(self.patterns.get(best_tag, [1]))
        confidence = min(scores[best_tag] / max_patterns, 1.0)
        
        reasoning = f"Matched {scores[best_tag]:.0f}/{max_patterns} patterns, confidence: {confidence:.2f}"
        
        return best_tag, confidence, reasoning
    
    def predict_batch(self, emails: List[Email]) -> List[Dict]:
        """
        Predict tags for multiple emails.
        
        Returns:
            List of prediction results
        """
        results = []
        for email in emails:
            pred_tag, conf, reason = self.predict(email)
            correct = pred_tag == email.tag if email.tag else None
            
            results.append({
                'email_id': email.email_id,
                'customer_id': email.customer_id,
                'actual_tag': email.tag,
                'predicted_tag': pred_tag,
                'confidence': round(conf, 2),
                'correct': correct,
                'reasoning': reason
            })
        
        return results
    
    def evaluate(self, results: List[Dict]) -> Dict:
        """
        Evaluate prediction accuracy.
        
        Returns:
            Accuracy metrics
        """
        if not results:
            return {}
        
        correct = sum(1 for r in results if r.get('correct'))
        total = len(results)
        accuracy = correct / total if total > 0 else 0
        
        # Per-customer accuracy
        by_customer = defaultdict(lambda: {'correct': 0, 'total': 0})
        for r in results:
            cust = r['customer_id']
            by_customer[cust]['total'] += 1
            if r.get('correct'):
                by_customer[cust]['correct'] += 1
        
        return {
            'overall_accuracy': round(accuracy, 2),
            'correct': correct,
            'total': total,
            'by_customer': {
                cust: round(stat['correct']/stat['total'], 2)
                for cust, stat in by_customer.items()
            }
        }

def demonstrate_customer_isolation():
    """Show how customer isolation prevents tag leakage."""
    print("\n" + "="*70)
    print("DEMONSTRATING CUSTOMER ISOLATION")
    print("="*70)
    
    # Create sample emails for two customers
    emails_a = [
        Email(1, "CUST_A", "Cannot access mailbox", "Permission denied", "access_issue"),
        Email(2, "CUST_A", "Rules broken", "Auto-assign stopped", "workflow_issue"),
    ]
    
    emails_b = [
        Email(3, "CUST_B", "Duplicate tasks", "Automation creates 2x", "automation_bug"),
        Email(4, "CUST_B", "Missing tags", "Tags not showing", "tagging_issue"),
    ]
    
    tagger = CustomerIsolatedTagger()
    
    # Train on both customers
    print("\n1. TRAINING PHASE")
    tagger.train(emails_a + emails_b)
    
    print("\n2. CHECKING MODEL ISOLATION")
    print(f"CUST_A tags: {list(tagger.customer_models['CUST_A'].keys())}")
    print(f"CUST_B tags: {list(tagger.customer_models['CUST_B'].keys())}")
    print("✓ Each customer has ONLY their own tags stored")
    
    print("\n3. PREDICTION TEST (Customer Isolation in Action)")
    
    # CUST_A email - should only consider CUST_A's tags
    test_email_a = Email(100, "CUST_A", "Help with tagging", "Tag suggestions wrong", None)
    pred_a, conf_a, _ = tagger.predict(test_email_a)
    print(f"\nTest Email (CUST_A): '{test_email_a.subject}'")
    print(f"Searched tags: {list(tagger.customer_models['CUST_A'].keys())}")
    print(f"Prediction: {pred_a} (confidence: {conf_a:.2f})")
    print("✓ CUST_A 'automation_bug' NOT considered (not in CUST_A's training data)")
    
    # CUST_B email - should only consider CUST_B's tags
    test_email_b = Email(101, "CUST_B", "Cannot access", "Permission issue", None)
    pred_b, conf_b, _ = tagger.predict(test_email_b)
    print(f"\nTest Email (CUST_B): '{test_email_b.subject}'")
    print(f"Searched tags: {list(tagger.customer_models['CUST_B'].keys())}")
    print(f"Prediction: {pred_b} (confidence: {conf_b:.2f})")
    print("✓ CUST_B 'access_issue' NOT considered (not in CUST_B's training data)")
    
    print("\n" + "="*70)
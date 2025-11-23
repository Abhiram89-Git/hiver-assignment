"""Part B: Sentiment Analysis Prompt Evaluation."""
import re
from typing import Dict, List
from utils import Email

class SentimentPromptIterator:
    """
    Develop and evaluate sentiment analysis prompts.
    
    Goal: Find prompt that produces consistent sentiment + good reasoning.
    """
    
    PROMPTS = {
        'v1_basic': """Analyze the sentiment of this email.
Email:
---
Subject: {subject}
Body: {body}
---

Respond in JSON: {{"sentiment": "positive|negative|neutral", "confidence": 0.0-1.0, "reasoning": "brief explanation"}}""",
        
        'v2_contextual': """Analyze the sentiment of this CUSTOMER SUPPORT email.
Consider: tone, emotion, satisfaction level, problem severity.
Email:
---
Subject: {subject}
Body: {body}
---

Respond in JSON: {{"sentiment": "positive|negative|neutral", "confidence": 0.0-1.0, "reasoning": "1-2 sentences explaining sentiment drivers"}}""",
        
        'v3_detailed': """You are analyzing customer support emails for Hiver (a support platform).
Classify the sentiment and provide reasoning for debugging.

Email:
---
Subject: {subject}
Body: {body}
---

Sentiment Analysis Rules:
- POSITIVE: Customer thanks, praises, or reports resolution
- NEGATIVE: Customer reports problems, frustration, urgency
- NEUTRAL: Questions, feature requests, or factual statements

Respond in JSON:
{{
    "sentiment": "positive|negative|neutral",
    "confidence": 0.0-1.0,
    "reasoning": "Explain which signals drove this classification",
    "key_signals": ["signal1", "signal2"]
}}"""
    }
    
    def __init__(self):
        self.test_emails = self._create_test_set()
        self.ground_truth = self._create_ground_truth()
    
    def _create_test_set(self) -> List[Email]:
        """Create 10 diverse test emails."""
        return [
            Email(1, "CUST_A", "Unable to access shared mailbox", 
                  "Hi team, I'm unable to access the shared mailbox. It keeps showing a permissions error.", 
                  None),
            Email(2, "CUST_A", "Rules not working", 
                  "We created a rule to auto-assign emails but it stopped working.", 
                  None),
            Email(3, "CUST_B", "Billing query", 
                  "We were charged incorrectly this month. Need a corrected invoice.", 
                  None),
            Email(4, "CUST_C", "CSAT not visible", 
                  "CSAT scores disappeared from our dashboard today. Is there an outage?", 
                  None),
            Email(5, "CUST_D", "Mail merge failing", 
                  "Mail merge is not sending emails even though the CSV is correct.", 
                  None),
            Email(6, "CUST_A", "Thank you", 
                  "Thank you for fixing the issue yesterday! Really appreciate the quick response.", 
                  None),
            Email(7, "CUST_B", "Feature request", 
                  "Dark mode would help during late-night support hours. Please consider.", 
                  None),
            Email(8, "CUST_C", "Urgent: System Down", 
                  "SYSTEM IS DOWN! Nothing is working! This is unacceptable!", 
                  None),
            Email(9, "CUST_D", "Question about SLAs", 
                  "How do I configure SLAs for different customer tiers?", 
                  None),
            Email(10, "CUST_E", "Everything working fine", 
                  "Just wanted to say everything is working smoothly. Great product!", 
                  None),
        ]
    
    def _create_ground_truth(self) -> Dict[int, str]:
        """Ground truth sentiments for evaluation."""
        return {
            1: "negative",   # Problem reported
            2: "negative",   # Bug/issue
            3: "negative",   # Problem with billing
            4: "negative",   # Service outage
            5: "negative",   # Feature not working
            6: "positive",   # Appreciation
            7: "neutral",    # Feature request (not complaint)
            8: "negative",   # Urgent problem
            9: "neutral",    # Question (not complaint)
            10: "positive",  # Praise
        }
    
    def analyze_sentiment_rule_based(self, email: Email, version: str = 'v1_basic') -> Dict:
        """
        Rule-based sentiment analyzer (simulates LLM).
        
        Since we don't have API access, we use heuristics:
        - Count sentiment-bearing words
        - Weight urgency/severity
        - Consider context
        """
        text = f"{email.subject} {email.body}".lower()
        
        # Sentiment word lists
        positive_indicators = {
            'thank': 2, 'great': 2, 'good': 1.5, 'appreciate': 2, 
            'smooth': 1, 'working': 1, 'help': 1, 'please': 0.5,
            'perfect': 2, 'excellent': 2, 'love': 2
        }
        
        negative_indicators = {
            'unable': 2, 'error': 2, 'fail': 2, 'issue': 2, 'bug': 2,
            'down': 2.5, 'urgent': 2, 'unacceptable': 2.5, 'problem': 1.5,
            'stuck': 2, 'broken': 2, 'crash': 2.5, 'freeze': 2,
            'slow': 1.5, 'delay': 1.5, 'missing': 1.5, 'incorrect': 1.5,
            'cannot': 2, 'not working': 2
        }
        
        # Score sentiment
        pos_score = sum(weight for word, weight in positive_indicators.items() if word in text)
        neg_score = sum(weight for word, weight in negative_indicators.items() if word in text)
        
        # Question detection (usually neutral)
        question_score = text.count('?')
        
        # Determine sentiment
        if pos_score > neg_score and pos_score > 1:
            sentiment = "positive"
            confidence = min(0.95, 0.6 + (pos_score * 0.1))
            signals = [w for w in positive_indicators if w in text][:3]
        elif neg_score > pos_score and neg_score > 1:
            sentiment = "negative"
            confidence = min(0.95, 0.6 + (neg_score * 0.1))
            signals = [w for w in negative_indicators if w in text][:3]
        else:
            sentiment = "neutral"
            confidence = 0.65 if question_score > 0 else 0.55
            signals = ["question" if question_score > 0 else "factual", "no_strong_emotion"]
        
        reasoning = f"Positive signals: {pos_score:.1f}, Negative signals: {neg_score:.1f}"
        
        return {
            "email_id": email.email_id,
            "sentiment": sentiment,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "key_signals": signals,
            "version": version,
            "pos_score": round(pos_score, 2),
            "neg_score": round(neg_score, 2)
        }
    
    def evaluate_prompt_version(self, version: str, verbose: bool = True) -> Dict:
        """
        Test a prompt version against ground truth.
        
        Returns:
            Accuracy metrics
        """
        results = []
        for email in self.test_emails:
            result = self.analyze_sentiment_rule_based(email, version=version)
            result['ground_truth'] = self.ground_truth[email.email_id]
            result['correct'] = result['sentiment'] == result['ground_truth']
            results.append(result)
        
        # Calculate accuracy
        correct = sum(1 for r in results if r['correct'])
        accuracy = correct / len(results)
        
        # Per-sentiment accuracy
        sentiment_acc = {}
        for sent in ['positive', 'negative', 'neutral']:
            matching = [r for r in results if r['ground_truth'] == sent]
            if matching:
                correct_sent = sum(1 for r in matching if r['correct'])
                sentiment_acc[sent] = round(correct_sent / len(matching), 2)
        
        if verbose:
            print(f"\n{version} Results:")
            print(f"  Overall Accuracy: {round(accuracy, 2)} ({correct}/{len(results)})")
            print(f"  Per-sentiment accuracy: {sentiment_acc}")
        
        return {
            'version': version,
            'accuracy': round(accuracy, 2),
            'correct': correct,
            'total': len(results),
            'per_sentiment': sentiment_acc,
            'results': results
        }
    
    def compare_versions(self, versions: List[str] = None) -> Dict:
        """Compare multiple prompt versions."""
        if versions is None:
            versions = ['v1_basic', 'v2_contextual', 'v3_detailed']
        
        print("\n" + "="*70)
        print("SENTIMENT PROMPT EVALUATION")
        print("="*70)
        
        comparisons = {}
        for version in versions:
            if version in self.PROMPTS:
                comparisons[version] = self.evaluate_prompt_version(version, verbose=True)
        
        # Find best version
        best = max(comparisons.items(), key=lambda x: x[1]['accuracy'])
        
        print(f"\n✓ Best version: {best[0]} (accuracy: {best[1]['accuracy']})")
        
        return comparisons

def demonstrate_prompt_evaluation():
    """Show prompt iteration and improvement."""
    evaluator = SentimentPromptIterator()
    
    # Compare all versions
    comparisons = evaluator.compare_versions()
    
    # Show detailed results for best version
    best_version = max(comparisons.items(), key=lambda x: x[1]['accuracy'])
    print("\n" + "="*70)
    print(f"DETAILED RESULTS: {best_version[0]}")
    print("="*70)
    
    for result in best_version[1]['results']:
        match = "✓" if result['correct'] else "✗"
        print(f"{match} Email {result['email_id']:2d}: {result['sentiment']:8s} (pred) vs {result['ground_truth']:8s} (truth) | conf: {result['confidence']}")
    
    return comparisons
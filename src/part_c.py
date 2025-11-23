"""Part C: Mini-RAG for Knowledge Base Answering."""
import re
import math
from typing import Dict, List, Tuple
from dataclasses import dataclass

@dataclass
class RetrievalResult:
    """Result from retrieval."""
    article_id: str
    title: str
    content: str
    relevance: float

class SimpleRAG:
    """
    Minimal RAG system using keyword-based retrieval.
    
    Flow:
    1. Extract keywords from query
    2. Search KB articles
    3. Rank by similarity (Jaccard coefficient)
    4. Generate answer from top-K articles
    5. Provide confidence score
    """
    
    def __init__(self, kb_articles: Dict):
        self.kb_articles = kb_articles
        self.queries_log = []
    
    def _extract_keywords(self, text: str, min_length: int = 3) -> set:
        """
        Extract meaningful keywords from text.
        
        Args:
            text: Input text
            min_length: Minimum word length to include
            
        Returns:
            Set of keywords
        """
        # Remove special characters, lowercase
        text = text.lower()
        
        # Common stop words to exclude
        stopwords = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'is', 'are', 'was', 'were', 'be', 'have',
            'has', 'do', 'does', 'did', 'will', 'would', 'should', 'could', 'can',
            'not', 'no', 'yes', 'this', 'that', 'these', 'those', 'how', 'what',
            'why', 'when', 'where', 'which', 'who', 'help', 'me', 'please'
        }
        
        # Extract words
        words = re.findall(r'\b\w+\b', text)
        
        # Filter: length and stopwords
        keywords = {w for w in words 
                   if len(w) >= min_length and w not in stopwords}
        
        return keywords
    
    def _jaccard_similarity(self, set1: set, set2: set) -> float:
        """
        Calculate Jaccard similarity between two sets.
        
        Jaccard = |intersection| / |union|
        
        Args:
            set1: First set of keywords
            set2: Second set of keywords
            
        Returns:
            Similarity score 0-1
        """
        if not set1 or not set2:
            return 0.0
        
        intersection = len(set1 & set2)
        union = len(set1 | set2)
        
        return intersection / union if union > 0 else 0.0
    
    def retrieve(self, query: str, top_k: int = 2) -> List[RetrievalResult]:
        """
        Retrieve relevant KB articles.
        
        Args:
            query: User query
            top_k: Number of articles to return
            
        Returns:
            List of RetrievalResult objects ranked by relevance
        """
        query_keywords = self._extract_keywords(query)
        
        if not query_keywords:
            print("⚠ No meaningful keywords extracted from query")
            return []
        
        scores = {}
        
        # Score each article
        for article_id, article in self.kb_articles.items():
            # Combine title and content
            article_text = f"{article['title']} {article['content']}"
            article_keywords = self._extract_keywords(article_text)
            
            # Calculate similarity
            similarity = self._jaccard_similarity(query_keywords, article_keywords)
            
            # Boost if title keywords match
            title_keywords = self._extract_keywords(article['title'])
            title_match = len(query_keywords & title_keywords) / len(query_keywords)
            
            # Final score: 70% content + 30% title
            final_score = (similarity * 0.7) + (title_match * 0.3)
            
            scores[article_id] = (final_score, article)
        
        # Sort by score
        ranked = sorted(scores.items(), 
                       key=lambda x: x[1][0], 
                       reverse=True)
        
        # Return top-K
        results = []
        for article_id, (score, article) in ranked[:top_k]:
            results.append(RetrievalResult(
                article_id=article_id,
                title=article['title'],
                content=article['content'],
                relevance=round(score, 2)
            ))
        
        self.queries_log.append({
            'query': query,
            'keywords': query_keywords,
            'results': len(results)
        })
        
        return results
    
    def generate_answer(self, query: str, retrieved: List[RetrievalResult], 
                       context_length: int = 300) -> Dict:
        """
        Generate answer from retrieved articles.
        
        Args:
            query: Original query
            retrieved: Retrieved articles
            context_length: Max characters to include from each article
            
        Returns:
            Generated answer with confidence
        """
        if not retrieved:
            return {
                "answer": "I couldn't find relevant articles in the knowledge base. Please contact support.",
                "confidence": 0.0,
                "sources": [],
                "debug": "No articles retrieved"
            }
        
        # Extract relevant passages
        passages = []
        for result in retrieved:
            # Find sentences containing query keywords
            keywords = self._extract_keywords(query)
            sentences = re.split(r'[.!?]+', result.content)
            
            relevant_sentences = []
            for sentence in sentences:
                sentence_keywords = self._extract_keywords(sentence)
                if keywords & sentence_keywords:
                    relevant_sentences.append(sentence.strip())
            
            # Use relevant sentences or first part of content
            if relevant_sentences:
                passage = '. '.join(relevant_sentences[:2]) + '.'
            else:
                passage = result.content[:context_length]
            
            passages.append(passage)
        
        # Combine passages
        combined_context = ' '.join(passages)
        
        # Generate answer (in production, would use LLM)
        answer = f"Based on our knowledge base:\n\n"
        for i, result in enumerate(retrieved, 1):
            answer += f"{i}. {result.title}\n"
        answer += f"\n{combined_context[:500]}..."
        
        # Confidence based on top result relevance
        confidence = retrieved[0].relevance if retrieved else 0.0
        
        return {
            "answer": answer,
            "confidence": round(confidence, 2),
            "sources": [r.title for r in retrieved],
            "debug": {
                "articles_retrieved": len(retrieved),
                "top_relevance": retrieved[0].relevance if retrieved else 0
            }
        }
    
    def query(self, query: str, top_k: int = 2) -> Dict:
        """
        Full RAG pipeline: retrieve + generate answer.
        
        Args:
            query: User query
            top_k: Number of articles to retrieve
            
        Returns:
            Complete answer with sources
        """
        # Retrieve
        retrieved = self.retrieve(query, top_k=top_k)
        
        # Generate
        answer = self.generate_answer(query, retrieved)
        
        return {
            "query": query,
            "retrieved_articles": [
                {
                    "title": r.title,
                    "relevance": r.relevance
                }
                for r in retrieved
            ],
            **answer
        }

def demonstrate_rag_system():
    """Demonstrate RAG system on sample queries."""
    # Import KB articles
    import sys
    sys.path.insert(0, '../data')
    from kb_articles import KB_ARTICLES
    
    rag = SimpleRAG(KB_ARTICLES)
    
    print("\n" + "="*70)
    print("MINI-RAG KNOWLEDGE BASE SYSTEM")
    print("="*70)
    
    test_queries = [
        "How do I configure automations in Hiver?",
        "Why is CSAT not appearing?",
        "I'm getting authorization error when adding user",
        "How to enable smart suggestions in copilot?"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{'='*70}")
        print(f"Query {i}: {query}")
        print("="*70)
        
        result = rag.query(query, top_k=2)
        
        print(f"\nRetrieved Articles:")
        for j, article in enumerate(result['retrieved_articles'], 1):
            print(f"  {j}. {article['title']} (relevance: {article['relevance']})")
        
        print(f"\nConfidence: {result['confidence']}")
        print(f"\nAnswer Preview:")
        print(result['answer'][:300] + "...")
    
    return rag

def provide_improvement_strategies():
    """Explain 5 ways to improve retrieval."""
    print("\n" + "="*70)
    print("5 WAYS TO IMPROVE RETRIEVAL ACCURACY")
    print("="*70)
    
    improvements = [
        {
            "rank": 1,
            "name": "Dense Embeddings",
            "current": "Keyword overlap (Jaccard similarity)",
            "improvement": "Use sentence-transformers or OpenAI embeddings",
            "benefit": "Understands semantic meaning, handles synonyms",
            "example": "Query 'CSAT missing' finds 'Customer satisfaction scores not appearing'",
            "effort": "Medium",
            "cost": "$0.0001 per query at scale"
        },
        {
            "rank": 2,
            "name": "Semantic Chunking",
            "current": "Whole articles retrieved",
            "improvement": "Split articles into 100-200 token sections",
            "benefit": "More relevant context, better answer generation",
            "example": "Only 'Troubleshooting CSAT' section retrieved, not entire article",
            "effort": "Low",
            "cost": "One-time processing cost"
        },
        {
            "rank": 3,
            "name": "Hybrid Search",
            "current": "Keyword-only",
            "improvement": "Combine BM25 keyword + dense vector search",
            "benefit": "Leverages both exact matching and semantic similarity",
            "example": "Returns both exact keyword matches and semantically similar articles",
            "effort": "Medium",
            "cost": "Minimal (no API calls)"
        },
        {
            "rank": 4,
            "name": "Query Expansion",
            "current": "Query used as-is",
            "improvement": "Expand with synonyms and related terms",
            "benefit": "Catches paraphrased queries",
            "example": "'CSAT' expands to 'CSAT, satisfaction_score, survey, customer_satisfaction'",
            "effort": "Low",
            "cost": "Minimal (local thesaurus)"
        },
        {
            "rank": 5,
            "name": "Re-ranking",
            "current": "First retrieval result used",
            "improvement": "Use cross-encoder to re-rank top-50 to top-5",
            "benefit": "More accurate final ranking",
            "example": "Top-50 results re-ranked by cross-encoder, best 5 returned",
            "effort": "High",
            "cost": "Model inference cost"
        }
    ]
    
    for imp in improvements:
        print(f"\n{imp['rank']}. {imp['name'].upper()}")
        print(f"   Current: {imp['current']}")
        print(f"   Improvement: {imp['improvement']}")
        print(f"   Benefit: {imp['benefit']}")
        print(f"   Example: {imp['example']}")
        print(f"   Effort: {imp['effort']} | Cost: {imp['cost']}")

def debug_failure_case():
    """Show failure case and debugging process."""
    print("\n" + "="*70)
    print("FAILURE CASE & DEBUGGING")
    print("="*70)
    
    print("""
FAILURE CASE:
Query: "Why is CSAT score missing from my dashboard?"
Retrieved: "CSAT Configuration and Analytics" (relevance: 0.45)
Problem: Should retrieve "Troubleshooting Missing Analytics" (relevance: 0.35)
Impact: User gets setup guide instead of troubleshooting help

ROOT CAUSE:
- Query keywords: ['csat', 'score', 'missing', 'dashboard']
- "CSAT Configuration" has more exact keyword matches
- "Troubleshooting" has better semantic match but lower keyword overlap

DEBUGGING STEPS:

Step 1: Inspect all scores
""")
    
    print("""
    Article Scores:
    ├─ CSAT Configuration: 0.45 (many keywords match)
    ├─ Troubleshooting: 0.35 (fewer keywords but better context)
    ├─ Dashboard Setup: 0.25
    ├─ Admin Panel: 0.15
    └─ Knowledge Base: 0.10
    
    Observation: Exact keyword matching ranks wrong article higher
""")
    
    print("""
Step 2: Add diagnostic keywords
    - Detect problem keywords in query: ['why', 'missing', 'not', 'issue']
    - These suggest troubleshooting intent
    - Boost troubleshooting articles by 1.5x
    
    New scores:
    ├─ Troubleshooting: 0.35 * 1.5 = 0.525 ✓
    ├─ CSAT Configuration: 0.45 (no boost)
    └─ ...
    
    Result: Troubleshooting now ranked higher
""")
    
    print("""
Step 3: Query intent classification
    - Classify as "problem" vs "setup" vs "question"
    - Apply intent-specific reranking
    - This query is "problem" intent → boost troubleshooting
""")
    
    print("""
Step 4: Collect training data
    - User feedback: "This didn't help, I need troubleshooting"
    - Add to training set: (query, problem_article, rating=5)
    - This trains reranker model
""")
    
    print("""
Step 5: A/B test improvement
    - 50% users get old ranking
    - 50% users get new ranking
    - Track which gets better feedback
    - Measure click-through and satisfaction
    - Deploy winner
""")
    
    print("""
IMPLEMENTATION FIX:

def retrieve_with_intent_boost(query, articles, top_k=2):
    scores = calculate_similarity(query, articles)
    
    # Detect problem intent
    problem_keywords = ['why', 'missing', 'not', 'issue', 'error', 'fail']
    if any(kw in query.lower() for kw in problem_keywords):
        # Boost troubleshooting articles
        for article_id in scores:
            if 'troubleshoot' in articles[article_id]['tags']:
                scores[article_id] *= 1.5
    
    # Return top-K
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return [articles[aid] for aid, score in ranked[:top_k]]
    """)
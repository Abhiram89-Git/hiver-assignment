"""Unit tests for Part C."""
import sys
sys.path.insert(0, '../src')
sys.path.insert(0, '../data')

from part_c import SimpleRAG
from kb_articles import KB_ARTICLES

def test_keyword_extraction():
    """Test keyword extraction."""
    rag = SimpleRAG(KB_ARTICLES)
    
    keywords = rag._extract_keywords("How do I configure automations in Hiver?")
    
    assert 'configure' in keywords, "Should extract 'configure'"
    assert 'automations' in keywords, "Should extract 'automations'"
    assert 'hiver' in keywords, "Should extract 'hiver'"
    
    print(f"✓ Extracted keywords: {keywords}")

def test_jaccard_similarity():
    """Test similarity calculation."""
    rag = SimpleRAG(KB_ARTICLES)
    
    set1 = {'configure', 'automation', 'setup'}
    set2 = {'configure', 'automation', 'workflow'}
    
    similarity = rag._jaccard_similarity(set1, set2)
    
    assert 0 < similarity < 1, "Similarity should be between 0 and 1"
    assert similarity > 0.3, "Should have decent overlap"
    
    print(f"✓ Jaccard similarity: {similarity:.2f}")

def test_retrieval():
    """Test article retrieval."""
    rag = SimpleRAG(KB_ARTICLES)
    
    query = "How do I configure automations?"
    results = rag.retrieve(query, top_k=2)
    
    assert len(results) > 0, "Should retrieve at least one article"
    assert results[0].relevance >= 0, "Should have relevance score"
    
    print(f"✓ Retrieved {len(results)} articles")
    for r in results:
        print(f"  - {r.title} (relevance: {r.relevance})")

def test_full_pipeline():
    """Test complete RAG pipeline."""
    rag = SimpleRAG(KB_ARTICLES)
    
    query = "Why is CSAT not appearing?"
    result = rag.query(query, top_k=2)
    
    assert 'answer' in result, "Should generate answer"
    assert 'confidence' in result, "Should have confidence score"
    assert result['confidence'] >= 0, "Confidence should be non-negative"
    
    print(f"✓ Full pipeline executed")
    print(f"  Query: {result['query']}")
    print(f"  Confidence: {result['confidence']}")
    print(f"  Sources: {result['sources']}")

if __name__ == "__main__":
    test_keyword_extraction()
    test_jaccard_similarity()
    test_retrieval()
    test_full_pipeline()
    print("\n✓ All Part C tests passed!")
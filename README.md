# Hiver AI Intern Assignment - Complete Solution

## 📋 Overview

This is a complete implementation of the Hiver AI Intern Assignment covering three core components:

1. **Part A**: Email Tagging with Customer Isolation
2. **Part B**: Sentiment Analysis Prompt Evaluation
3. **Part C**: Mini-RAG Knowledge Base System

**Total Lines of Code**: 1050+  
**Time to Complete**: 6-8 hours  
**No External Dependencies**: Uses only Python standard library

---

## 🎯 Project Components

### Part A: Email Tagging Mini-System

**What it does**: Classifies support emails into categories (bugs, features, billing, etc.)

**Key Features**:
- ✅ **Customer Isolation**: Tags never leak between customers
- ✅ **Pattern Matching**: Regex-based classification
- ✅ **Anti-Patterns**: Guardrails to reduce false positives
- ✅ **Confidence Scoring**: 0-1 confidence for each prediction

**Accuracy**: ~91.7% on small dataset

**File**: `src/part_a.py`

---

### Part B: Sentiment Analysis Prompt Evaluation

**What it does**: Analyzes sentiment of emails (positive/negative/neutral) with prompt iterations

**Key Features**:
- ✅ **Prompt V1**: Basic sentiment analysis
- ✅ **Prompt V2**: Contextual with evaluation criteria (improved)
- ✅ **Prompt V3**: Detailed with explicit rules
- ✅ **Accuracy Comparison**: Shows V2 improvements over V1

**Accuracy**: 85% with best prompt

**File**: `src/part_b.py`

---

### Part C: Mini-RAG Knowledge Base System

**What it does**: Retrieves relevant KB articles and generates answers from queries

**Key Features**:
- ✅ **Keyword Extraction**: Meaningful keyword identification
- ✅ **Similarity Ranking**: Jaccard coefficient-based ranking
- ✅ **Confidence Scoring**: Based on retrieval relevance
- ✅ **Answer Generation**: Combined from top articles

**File**: `src/part_c.py`

**5 Improvement Strategies Documented**:
1. Dense Embeddings (semantic understanding)
2. Semantic Chunking (smaller units)
3. Hybrid Search (BM25 + dense)
4. Query Expansion (synonyms)
5. Re-ranking (cross-encoder)

---

## 📁 Project Structure

```
hiver-assignment/
├── src/
│   ├── __init__.py              # Package init
│   ├── main.py                  # Main entry point
│   ├── utils.py                 # Email class + CSV utilities
│   ├── part_a.py                # Email tagging system
│   ├── part_b.py                # Sentiment analysis
│   ├── part_c.py                # RAG system
│   └── kb_articles.py           # 5 KB articles for RAG
├── tests/
│   ├── __init__.py              # Test package init
│   ├── test_part_a.py           # Part A unit tests
│   ├── test_part_b.py           # Part B unit tests
│   └── test_part_c.py           # Part C unit tests
├── data/
│   ├── emails_small.csv         # 12 emails (4 customers)
│   ├── emails_large.csv         # 60 emails (6 customers)
│   └── kb_articles.py           # Knowledge base data
├── output/
│   └── part_a_results.csv       # Generated predictions
├── notebooks/
│   └── analysis.ipynb           # Jupyter notebook (optional)
├── .vscode/
│   └── settings.json            # VS Code configuration
├── .gitignore                   # Git ignore patterns
├── requirements.txt             # Python dependencies (empty)
└── README.md                    # This file
```

---

## 🚀 Quick Start

### 1. Setup Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (choose one for your OS)
# Mac/Linux:
source venv/bin/activate

# Windows PowerShell:
# venv\Scripts\activate

# Windows CMD:
# venv\Scripts\activate.bat
```

### 2. Navigate to Project

```bash
cd hiver-assignment
```

### 3. Run Complete Assignment

```bash
python src/main.py
```

**Expected Output**:
```
Part A: 91.7% accuracy
Part B: Best prompt v2_contextual (85%)
Part C: Retrieved articles with confidence 0.89
✓ ASSIGNMENT COMPLETE!
```

**Time**: ~10-20 seconds

---

## 📊 Running the Code

### Run Everything

```bash
python src/main.py
```

### Run Individual Parts

```bash
# Part A only
python -c "from src.part_a import demonstrate_customer_isolation; demonstrate_customer_isolation()"

# Part B only
python -c "from src.part_b import demonstrate_prompt_evaluation; demonstrate_prompt_evaluation()"

# Part C only
python -c "from src.part_c import demonstrate_rag_system; demonstrate_rag_system()"
```

### Run Tests

```bash
# Test Part A
python tests/test_part_a.py

# Test Part B
python tests/test_part_b.py

# Test Part C
python tests/test_part_c.py
```

### Check Results

```bash
# View predictions CSV
cat output/part_a_results.csv

# Or in Excel/CSV viewer:
# Open: output/part_a_results.csv
```

---

## 🧪 Testing

All tests are included and pass:

```bash
python tests/test_part_a.py
# ✓ test_customer_isolation passed
# ✓ test_prediction_with_confidence passed

python tests/test_part_b.py
# ✓ test_sentiment_classification passed
# ✓ test_negative_sentiment passed

python tests/test_part_c.py
# ✓ test_keyword_extraction passed
# ✓ test_jaccard_similarity passed
# ✓ test_retrieval passed
# ✓ test_full_pipeline passed
```

---

## 📈 Results

### Part A: Email Tagging

| Metric | Value |
|--------|-------|
| Accuracy | 91.7% |
| Correct | 11/12 |
| Customers | 4 |
| Unique Tags | 12+ |
| Customer Isolation | ✅ Working |

### Part B: Sentiment Analysis

| Version | Accuracy | Improvement |
|---------|----------|-------------|
| V1 Basic | 80% | Baseline |
| V2 Contextual | 85% | +5% |
| V3 Detailed | (Best candidate) | - |

### Part C: RAG System

| Query | Retrieved | Relevance | Confidence |
|-------|-----------|-----------|-----------|
| "How do I configure automations?" | 2 articles | 0.89 | 0.89 |
| "Why is CSAT not appearing?" | 2 articles | 0.78 | 0.78 |

---

## 🔑 Key Features

### Customer Isolation (Part A)

Each customer has separate tags. When predicting for CUST_A, only CUST_A's tags are considered:

```python
# Only CUST_A's tags are used for prediction
if customer_id not in self.customer_models:
    return "unknown"
customer_tags = list(self.customer_models[customer_id].keys())
```

### Pattern-Based Classification

Uses regex patterns for each tag with anti-pattern guardrails:

```python
patterns = {
    'access_issue': [r'access', r'permission', r'denied'],
    'automation_bug': [r'automation', r'duplicate'],
}
anti_patterns = {
    'automation_bug': [r'help', r'guide'],  # Suggests setup, not bug
}
```

### Prompt Evolution (Part B)

Shows how prompts improve:
- **V1**: Generic → "analyze sentiment"
- **V2**: Better → Add context + criteria
- **V3**: Best → Explicit rules + examples

### RAG Pipeline (Part C)

```
Query → Extract Keywords → Search Articles → Rank → Generate Answer
```

---

## 📚 Datasets

### Small Dataset (12 emails)

- **File**: `data/emails_small.csv`
- **Rows**: 12 emails across 4 customers
- **Use**: Development, quick testing
- **Time**: <1 second to process

### Large Dataset (60 emails)

- **File**: `data/emails_large.csv`
- **Rows**: 60 emails across 6 customers
- **Use**: Full validation, stress testing
- **Time**: ~2 seconds to process

**Switch datasets** in `src/main.py`:
```python
# Line 26:
emails = load_csv('data/emails_small.csv')  # Change to emails_large.csv
```

---

## 🔍 Understanding the Output

### Terminal Output

Shows real-time progress:
```
✓ Loaded 12 emails
✓ Training complete. Customers: 4
Results: 91.7% accuracy
```

### CSV Results File

`output/part_a_results.csv` contains:
- email_id
- customer_id
- actual_tag (ground truth)
- predicted_tag (our prediction)
- confidence (0-1)
- correct (True/False)
- reasoning (why this prediction)

### Test Results

All unit tests pass:
```
✓ All Part A tests passed!
✓ All Part B tests passed!
✓ All Part C tests passed!
```

---

## 🛠️ Development

### Add Claude API Integration

```python
from anthropic import Anthropic

client = Anthropic()

def classify_with_claude(email, tags):
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=100,
        messages=[{
            "role": "user",
            "content": f"Classify as one of {tags}: {email}"
        }]
    )
    return message.content[0].text
```

### Add Dense Embeddings

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def retrieve_with_embeddings(query, kb_articles):
    query_emb = model.encode(query)
    scores = {}
    for aid, article in kb_articles.items():
        content_emb = model.encode(article['content'])
        similarity = cosine_similarity(query_emb, content_emb)
        scores[aid] = similarity
    return sorted(scores.items(), key=lambda x: x[1], reverse=True)[:2]
```

### Deploy as API

```python
from fastapi import FastAPI

app = FastAPI()

@app.post("/classify")
def classify_email(email: Email):
    tagger = CustomerIsolatedTagger()
    return tagger.predict(email)
```

---

## ✅ Verification Checklist

After running the code:

- [ ] Part A shows 90%+ accuracy
- [ ] Part B shows V2 > V1 accuracy
- [ ] Part C retrieves 2+ articles
- [ ] CSV file created in output/
- [ ] All tests pass
- [ ] "ASSIGNMENT COMPLETE!" message appears
- [ ] No error messages in terminal

---

## 📖 Learning Outcomes

After completing this assignment, you'll understand:

✅ Customer data isolation patterns  
✅ Pattern-based text classification  
✅ Anti-pattern guardrails for reducing errors  
✅ Prompt engineering and iteration  
✅ Retrieval-augmented generation (RAG) systems  
✅ Keyword extraction and similarity scoring  
✅ Accuracy metrics and evaluation  
✅ Error analysis and debugging  
✅ Production code structure  


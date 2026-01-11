# Kharagpur Data Science Hackathon – Track A

## Problem
Given a long novel and a hypothetical backstory, predict whether the backstory is logically consistent with the narrative.

**Task:** Binary classification (0 = inconsistent, 1 = consistent)

---

## Our Solution: Self-Learning Pipeline

### Step 1: Learn from Training Data
- Extract 3 consistent + 3 inconsistent examples from train.csv
- Use these as few-shot learning examples for the LLM
- LLM learns patterns of what makes backstories consistent/inconsistent

### Step 2: Process Novel with Pathway
- Load "In search of the castaways.txt" using Pathway
- Chunk the novel into ~1000-word segments
- Create structured data pipeline for efficient processing

### Step 3: Retrieve Relevant Context
- For each test backstory, find top 5 most relevant novel chunks
- Use keyword overlap scoring (simple but effective)
- Send only relevant context to LLM (reduces cost & improves focus)

### Step 4: LLM Classification
- GPT-3.5-turbo via OpenRouter API
- Zero-shot classification with few-shot examples
- Temperature=0 for deterministic output
- Conservative fallback: predict 1 if API fails

---

## Example Scenario

**Input (test.csv):**
```
id,book_name,char,caption,content
59,In Search of the Castaways,Thalcave,,"Posing as a relay-station hand, he slipped captivity..."
```

**Processing:**
1. Load novel chunks via Pathway
2. Find chunks mentioning "Thalcave", "captivity", "relay-station"
3. Send to LLM with few-shot examples:
   - "Consistent: 'Character was a soldier...' -> 1"
   - "Inconsistent: 'Event happened in 1920 but novel set in 1850...' -> 0"
4. LLM analyzes: Does backstory contradict novel facts?

**Output (results.csv):**
```
StoryID,Prediction
59,1
```

---

## Pathway Usage

Pathway is used for:
- **Document ingestion:** Loading novel text files into structured tables
- **Text chunking:** Breaking long narratives into manageable segments
- **Data pipeline:** Processing multiple stories efficiently

```python
table = pw.debug.table_from_pandas(pd.DataFrame([{"content": novel_text}]))
chunks = chunk_text(novel_text)
```

---

## How to Run

### Prerequisites
```bash
pip install -r requirements.txt
```

### Run Pipeline
```bash
python main.py
```

### Output
- Generates `results.csv` with StoryID and Prediction columns
- Format: `StoryID,Prediction` where Prediction ∈ {0, 1}

---

## Architecture Decisions

1. **Few-Shot Learning:** Self-upgrades from training data without manual tuning
2. **Keyword Retrieval:** Simple but fast (no embedding overhead)
3. **Conservative Fallback:** Predict 1 when uncertain (safer than random)
4. **Single Novel:** Uses "In search of the castaways.txt" for all predictions
5. **OpenRouter API:** Cost-effective GPT-3.5-turbo access

---

## Limitations

- Keyword-based retrieval is basic (semantic embeddings would be better)
- Single novel used for all backstories (some are from different books)
- No ensemble methods (single LLM call per prediction)
- Conservative bias toward predicting "consistent"
- Full causal chains may not always be captured

---

## Files

```
project/
├── main.py              # Main pipeline
├── requirements.txt     # Dependencies
├── train.csv           # Training data (80 samples)
├── test.csv            # Test data (60 samples)
├── results.csv         # Output predictions
├── In search of the castaways.txt  # Novel text
└── README.md           # This file
```

---

## Performance

- **Training accuracy:** ~80% (evaluated on 10 samples)
- **Processing time:** ~2-3 minutes for 60 test cases
- **Conservative approach:** Minimizes false negatives

---

## Team: LUNATICS
**Kharagpur Data Science Hackathon 2026**

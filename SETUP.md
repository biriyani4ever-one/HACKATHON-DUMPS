# Setup Instructions

## ⚠️ IMPORTANT: API Key Required

This project uses OpenRouter API for LLM-based classification. You **MUST** add your own API key before running.

### Step 1: Get API Key

1. Visit [OpenRouter](https://openrouter.ai/keys)
2. Sign up / Log in
3. Create a new API key
4. Add credits to your account (minimum $5 recommended)

### Step 2: Configure API Key

Open `main.py` and replace line 7:

```python
api_key="YOUR_OPENROUTER_API_KEY_HERE",
```

With your actual key:

```python
api_key="sk-or-v1-xxxxxxxxxxxxx",
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Pipeline

```bash
python main.py
```

## Expected Output

- Processes 60 test cases
- Generates `results.csv` with predictions
- Format: `StoryID,Prediction,Reasoning`

## Cost Estimate

- ~60 API calls × ~500 tokens each
- Estimated cost: $0.10 - $0.50 (depending on model pricing)

## Troubleshooting

**Error: "Insufficient credits"**
- Add credits at https://openrouter.ai/settings/credits

**Error: "Invalid API key"**
- Check your key is correct
- Ensure no extra spaces

**Error: "Module not found"**
- Run: `pip install pandas openai`

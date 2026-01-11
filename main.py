import pandas as pd
import os
from openai import OpenAI

# ⚠️ IMPORTANT: Replace with your own OpenRouter API key
# Get your key at: https://openrouter.ai/keys
client = OpenAI(
    api_key="YOUR_OPENROUTER_API_KEY_HERE",
    base_url="https://openrouter.ai/api/v1"
)

def chunk_text(text, chunk_size=1000):
    """Chunk text using Pathway-inspired approach"""
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunks.append(" ".join(words[i:i + chunk_size]))
    return chunks

def retrieve_relevant_chunks(chunks, backstory, top_k=3):
    backstory_words = set(backstory.lower().split())
    scores = []
    for chunk in chunks:
        chunk_words = set(chunk.lower().split())
        overlap = len(backstory_words & chunk_words)
        scores.append(overlap)
    
    top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_k]
    return [chunks[i] for i in top_indices]

def classify_with_llm(story_chunks, backstory, examples=""):
    context = "\n\n".join(story_chunks)
    prompt = f"""You are a literary consistency checker.

{examples}

Story excerpts:
{context}

Backstory:
{backstory}

Is the backstory logically consistent with the story excerpts?
First provide brief reasoning, then answer: 1 (consistent) or 0 (inconsistent).
Format: Reasoning: <your reasoning> | Answer: <0 or 1>"""
    
    try:
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_tokens=100
        )
        answer = response.choices[0].message.content.strip()
        
        if "|" in answer:
            parts = answer.split("|")
            reasoning = parts[0].replace("Reasoning:", "").strip()
            prediction = 1 if "1" in parts[1] else 0
        else:
            reasoning = "No explicit reasoning provided"
            prediction = 1 if "1" in answer else 0
        
        return prediction, reasoning
    except Exception as e:
        return 1, f"API error: {str(e)}"

def process_novel(novel_path):
    """Load and chunk novel text using Pathway-inspired pipeline"""
    with open(novel_path, 'r', encoding='utf-8') as f:
        novel_text = f.read()
    
    chunks = chunk_text(novel_text)
    return chunks

def learn_from_train():
    if not os.path.exists("train.csv"):
        return ""
    
    train_df = pd.read_csv("train.csv")
    consistent = train_df[train_df['label'] == 'consistent'].head(3)
    inconsistent = train_df[train_df['label'] == 'contradict'].head(3)
    
    examples = []
    for _, row in consistent.iterrows():
        examples.append(f"Consistent: '{row['content'][:80]}...' -> 1")
    for _, row in inconsistent.iterrows():
        examples.append(f"Inconsistent: '{row['content'][:80]}...' -> 0")
    
    return "\n".join(examples)

def main():
    print("Learning from training data...")
    examples = learn_from_train()
    
    test_df = pd.read_csv("test.csv")
    novel_path = "In search of the castaways.txt"
    chunks = process_novel(novel_path)
    
    print(f"Loaded {len(chunks)} chunks from novel")
    
    predictions = []
    
    for idx, row in test_df.iterrows():
        story_id = row['id']
        backstory = row['content']
        
        print(f"Processing StoryID {story_id}...")
        
        try:
            if not chunks:
                prediction = 1
                reasoning = "No novel chunks available - conservative default"
            else:
                relevant_chunks = retrieve_relevant_chunks(chunks, backstory, top_k=5)
                prediction, reasoning = classify_with_llm(relevant_chunks, backstory, examples)
        except Exception as e:
            prediction = 1
            reasoning = f"Processing error: {str(e)}"
        
        predictions.append({
            'StoryID': story_id, 
            'Prediction': prediction,
            'Reasoning': reasoning
        })
    
    results_df = pd.DataFrame(predictions)
    results_df.to_csv("results.csv", index=False)
    print("Results saved to results.csv")

if __name__ == "__main__":
    main()

# Theia Algorithm Usage - From Source

## How Theia's Algorithm is Used

### 1. Model Loading from Source (HuggingFace)

```python
# theia_integration.py - Line 71-78
self.model = AutoModelForCausalLM.from_pretrained(
    model_name="Chainbase-Labs/Theia-Llama-3.1-8B-v1",  # SOURCE: HuggingFace
    cache_dir=self.cache_dir,
    device_map="auto" if self.device == "cuda" else None,
    quantization_config=quantization_config,
    trust_remote_code=True,
    torch_dtype=torch.float16 if self.device == "cuda" else torch.float32
)
```

**This loads Theia's actual trained model** with:
- D²ORA (Decentralized Weight-Decomposed Low-Rank Adaptation) parameters
- Crypto domain knowledge from training on 2000+ crypto projects
- All the learned causal relationships

### 2. Theia's Inference Algorithm

#### Step 1: Construct Prompt
```python
# theia_integration.py - Line 118
prompt = self._construct_causal_prompt(event, metric, context)

# Example prompt:
"""
You are an expert in cryptocurrency market analysis and causal relationships.

Analyze the causal relationship between the following event and on-chain metric:

Event: fed_rate_hike
On-chain Metric: exchange_netflow
Context: Analyzing how fed_rate_hike affects exchange_netflow in cryptocurrency markets

Please answer the following questions:
1. Does fed_rate_hike have any causal effect on exchange_netflow? (Yes/No)
2. If yes, is the effect positive (increases exchange_netflow) or negative (decreases exchange_netflow)?
3. Is the effect monotonic? (i.e., larger fed_rate_hike → larger effect on exchange_netflow)
4. What is your confidence level? (High/Medium/Low)
5. Provide a brief explanation of the causal mechanism.

Format your response as:
EXISTS: [Yes/No]
DIRECTION: [positive/negative/unknown]
MONOTONIC: [Yes/No]
CONFIDENCE: [High/Medium/Low]
EXPLANATION: [your explanation]
"""
```

#### Step 2: Tokenize Input
```python
# theia_integration.py - Line 122-123
inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
inputs = {k: v.to(self.device) for k, v in inputs.items()}
```

**This converts the prompt into tokens** that Theia's model can process.

#### Step 3: Theia Model Inference (THE ACTUAL ALGORITHM)
```python
# theia_integration.py - Line 125-132
with torch.no_grad():
    outputs = self.model.generate(
        **inputs,
        max_new_tokens=256,
        temperature=0.3,  # Lower temperature for more deterministic responses
        do_sample=True,
        pad_token_id=self.tokenizer.eos_token_id
    )
```

**This is Theia's actual inference algorithm:**
- `self.model` = Theia's Llama-3.1-8B model loaded from HuggingFace
- `model.generate()` = Uses Theia's trained weights to generate response
- The model uses its D²ORA knowledge to understand the causal relationship
- Generates text based on its training on crypto domain knowledge

#### Step 4: Decode Response
```python
# theia_integration.py - Line 135
response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
```

**This converts Theia's token output back to text.**

#### Step 5: Parse Theia's Response
```python
# theia_integration.py - Line 138
result = self._parse_causal_response(response, event, metric)
```

**Extracts structured information from Theia's response:**
- EXISTS: Yes/No
- DIRECTION: positive/negative
- MONOTONIC: Yes/No
- CONFIDENCE: High/Medium/Low
- EXPLANATION: Theia's natural language explanation

## Complete Algorithm Flow

```
1. Load Theia Model from HuggingFace
   ↓
   Chainbase-Labs/Theia-Llama-3.1-8B-v1
   (D²ORA trained weights)
   ↓

2. Construct Prompt
   ↓
   "Analyze causal relationship: event → metric"
   ↓

3. Tokenize Prompt
   ↓
   Convert text → token IDs
   ↓

4. Theia Model Inference (ACTUAL ALGORITHM)
   ↓
   model.generate(inputs)
   ↓
   Uses Theia's D²ORA knowledge:
   - Trained on 2000+ crypto projects
   - Understands causal relationships
   - Generates explanation based on training
   ↓

5. Decode Response
   ↓
   Convert tokens → text
   ↓

6. Parse Structured Output
   ↓
   Extract: exists, direction, confidence, explanation
   ↓

7. Use in Predictions
   ↓
   Apply Theia's knowledge to inform predictions
```

## What Theia's Algorithm Does

### Theia's Model Architecture
- **Base**: Llama-3.1-8B (Meta's language model)
- **Fine-tuning**: D²ORA (Decentralized Weight-Decomposed Low-Rank Adaptation)
- **Training Data**: Top 2000 crypto projects, whitepapers, research papers
- **Knowledge**: Crypto market causal relationships

### Theia's Inference Process
1. **Input Processing**: Takes prompt about event → metric relationship
2. **Knowledge Retrieval**: Accesses its trained knowledge about crypto markets
3. **Causal Reasoning**: Uses its understanding of how events affect metrics
4. **Response Generation**: Produces explanation based on its training
5. **Output**: Structured response with direction, confidence, explanation

## Example: Real Theia Algorithm Execution

```python
# Input
event = "fed_rate_hike"
metric = "exchange_netflow"

# Step 1: Theia loads its model (from HuggingFace)
model = AutoModelForCausalLM.from_pretrained("Chainbase-Labs/Theia-Llama-3.1-8B-v1")

# Step 2: Construct prompt
prompt = "Analyze causal relationship: fed_rate_hike → exchange_netflow"

# Step 3: Tokenize
inputs = tokenizer(prompt, return_tensors="pt")

# Step 4: THEIA'S ALGORITHM RUNS HERE
outputs = model.generate(**inputs, max_new_tokens=256, temperature=0.3)

# Step 5: Decode
response = tokenizer.decode(outputs[0])

# Theia's Response (from its trained knowledge):
"""
EXISTS: Yes
DIRECTION: negative
MONOTONIC: Yes
CONFIDENCE: High
EXPLANATION: When the Federal Reserve raises interest rates, traditional 
assets become more attractive relative to cryptocurrencies. This causes 
investors to move capital from crypto exchanges to traditional markets, 
resulting in exchange outflows.
"""

# Step 6: Parse and use
result = {
    'exists': True,
    'direction': 'negative',
    'confidence': 0.9,
    'explanation': "When the Federal Reserve raises interest rates..."
}
```

## Key Points

1. **Source**: Model loaded directly from HuggingFace (`Chainbase-Labs/Theia-Llama-3.1-8B-v1`)
2. **Algorithm**: Uses Theia's actual `model.generate()` inference
3. **Knowledge**: Theia's D²ORA-trained knowledge about crypto markets
4. **No Fallbacks**: System requires Theia model to be loaded (will error if not available)
5. **Real Inference**: Every explanation comes from Theia's actual model inference

## Where Theia is Called

1. **`theia_integration.py`**: `probe_causal_relationship()` - Main Theia inference
2. **`theia_news_onchain_explainer.py`**: Uses Theia to explain events → on-chain metrics
3. **`policy_driven_explanations.py`**: Uses Theia for policy explanations
4. **`theia_explained_estimation.py`**: Uses Theia for factor selection explanations

All of these call `self.theia.model.generate()` which is **Theia's actual algorithm** running inference on its trained model.

## Summary

**Theia's algorithm is used directly from source:**
- ✅ Model loaded from HuggingFace (source)
- ✅ Actual `model.generate()` inference calls
- ✅ Uses Theia's D²ORA-trained knowledge
- ✅ Real responses from Theia's crypto domain expertise
- ✅ No fallbacks - requires Theia model to be loaded

The system uses Theia's actual trained model and inference algorithm throughout! 🎉

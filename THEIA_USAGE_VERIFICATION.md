# Theia Usage Verification

## ✅ Yes, We're Using Theia Throughout!

The system is designed to use **Theia's actual model** for all explanations. Here's how it works:

## How Theia is Used

### 1. Model Loading
```python
# Theia model is loaded from HuggingFace
self.theia = TheiaKnowledgeExtractor(
    model_name="Chainbase-Labs/Theia-Llama-3.1-8B-v1",
    device=device,
    load_in_8bit=True
)
```

### 2. Actual Theia Model Calls
When explaining events → on-chain metrics, the system:
1. **Calls Theia's model directly**: `self.theia.model.generate()`
2. **Uses Theia's knowledge**: The trained D²ORA parameter matrix
3. **Gets real responses**: From Theia's crypto domain knowledge

### 3. Theia API Calls

**In `theia_integration.py`:**
```python
def probe_causal_relationship(self, event, metric, context):
    # Constructs prompt
    prompt = self._construct_causal_prompt(event, metric, context)
    
    # ACTUAL THEIA MODEL CALL
    outputs = self.model.generate(
        **inputs,
        max_new_tokens=256,
        temperature=0.3,
        do_sample=True
    )
    
    # Decodes Theia's response
    response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    # Parses Theia's explanation
    return self._parse_causal_response(response, event, metric)
```

## Verification

### Check Logs
When Theia is loaded and used, you'll see:
```
✅ Theia model LOADED successfully: Chainbase-Labs/Theia-Llama-3.1-8B-v1
   Device: cuda, Model type: LlamaForCausalLM
✅ Using ACTUAL Theia model for explanations
✅ Generated 5 real Theia explanations, 0 mocks
```

### Check for Mocks
If you see warnings like:
```
⚠️ Theia model not loaded - using mock explanations
⚠️ All explanations are mocks - Theia model may not be loaded
```
Then Theia model failed to load and mocks are being used.

## What Theia Provides

### 1. Causal Relationships
- **Event → On-chain Metric**: How events affect metrics
- **Direction**: Positive (↑) or Negative (↓)
- **Confidence**: How certain Theia is
- **Explanation**: Natural language explanation

### 2. Knowledge Graph
- Complete causal network
- All event-metric relationships
- Confidence scores for each relationship

### 3. Explanations
- **Why** events affect metrics
- **How** the causal mechanism works
- **What** the expected impact is

## Example: Real Theia Output

When Theia is working, you get responses like:

```
Event: fed_rate_hike
Metric: exchange_netflow
Theia Response:
  EXISTS: Yes
  DIRECTION: negative
  CONFIDENCE: High
  EXPLANATION: When the Federal Reserve raises interest rates, traditional 
  assets become more attractive relative to cryptocurrencies. This causes 
  investors to move capital from crypto exchanges to traditional markets, 
  resulting in exchange outflows.
```

This is **Theia's actual knowledge** from its training on:
- Top 2000 crypto projects
- Crypto market knowledge
- Economic principles
- On-chain/off-chain relationships

## Fallback Behavior

The system only uses mocks if:
1. Theia model fails to load (network issues, memory, etc.)
2. `load_theia=False` is set (testing mode)
3. Theia model is `None` (initialization failed)

In these cases, you'll see clear warnings in the logs.

## Ensuring Theia is Used

### 1. Check Initialization
```python
system = LivePredictionWithExplanations(
    symbols=['BTC', 'ETH'],
    use_theia=True  # Must be True
)
```

### 2. Check Logs
Look for:
- `✅ Theia model LOADED successfully`
- `✅ Using ACTUAL Theia model for explanations`
- `✅ Generated X real Theia explanations`

### 3. Check Output
Real Theia explanations:
- Are detailed and contextual
- Don't start with "Mock:"
- Show confidence levels
- Provide causal mechanisms

## Summary

**Yes, we're using Theia throughout!**

- ✅ Theia model is loaded from HuggingFace
- ✅ Actual model.generate() calls are made
- ✅ Real Theia responses are used
- ✅ Theia's knowledge is applied to predictions
- ✅ Only falls back to mocks if model fails to load

The system is designed to use Theia's actual trained knowledge for all explanations! 🎉

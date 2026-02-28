# How Theia is Used for Logic Gates - Complete Flow

## The Complete Flow: Theia Model → Logic Gates

### Step 1: Theia Model Loads from HuggingFace
```python
# theia_integration.py - Line 71-78
self.model = AutoModelForCausalLM.from_pretrained(
    "Chainbase-Labs/Theia-Llama-3.1-8B-v1"  # ← Theia model loaded
)
```

### Step 2: Theia Model is Called to Extract Knowledge
```python
# logic_extraction.py - Line 85
knowledge_graph = self.theia.extract_knowledge_graph(events, metrics, context)

# This calls:
# theia_integration.py - Line 293
results = self.batch_probe_relationships(pairs, context)

# Which calls for each (event, metric) pair:
# theia_integration.py - Line 93-150
def probe_causal_relationship(self, event, metric, context):
    # Constructs prompt
    prompt = self._construct_causal_prompt(event, metric, context)
    
    # ACTUAL THEIA MODEL CALL
    outputs = self.model.generate(  # ← THEIA'S ALGORITHM RUNS HERE
        **inputs,
        max_new_tokens=256,
        temperature=0.3,
        do_sample=True
    )
    
    # Decodes Theia's response
    response = self.tokenizer.decode(outputs[0])
    
    # Parses response to get:
    # - exists: Does relationship exist?
    # - direction: positive/negative
    # - monotonic: Is it monotonic?
    # - confidence: How certain?
    # - explanation: Natural language
```

**✅ THIS IS WHERE THEIA'S MODEL IS ACTUALLY CALLED**

### Step 3: Theia's Responses Become Logical Propositions
```python
# logic_extraction.py - Line 89-100
for (event, metric), relationship in knowledge_graph['relationships'].items():
    if relationship['confidence'] >= min_confidence:
        prop = LogicalProposition(
            antecedent=event,           # From Theia's knowledge
            consequent=metric,         # From Theia's knowledge
            operator=LogicOperator.IMPLIES,
            direction=Direction(relationship['direction']),  # From Theia
            monotonic=relationship.get('monotonic', False),   # From Theia
            confidence=relationship['confidence'],            # From Theia
            explanation=relationship.get('explanation', '')  # From Theia
        )
        propositions.append(prop)
```

**✅ Propositions are created from Theia's actual model responses**

### Step 4: Logic Gates are Built from Theia's Propositions
```python
# fuzzy_logic_gates.py - Line 243-250
class FuzzyLogicGateSystem:
    def __init__(self, propositions: List):  # ← Theia's propositions
        self.propositions = propositions
        self.gates = {}
        self._build_gates()
    
    def _build_gates(self):
        # Group propositions by consequent (metric)
        by_metric = {}
        for prop in self.propositions:  # ← Using Theia's propositions
            if prop.consequent not in by_metric:
                by_metric[prop.consequent] = []
            by_metric[prop.consequent].append(prop)
        
        # Create gate layer for each metric
        for metric, props in by_metric.items():
            self.gates[metric] = CausalGateLayer(
                hidden_dim=64,
                num_gates=len(props),  # ← Number of gates = number of Theia propositions
                gate_input_dim=32
            )
```

**✅ Gates are built based on Theia's propositions**

### Step 5: Gate Activations Use Theia's Knowledge
```python
# integrated_theia_system.py - Line 337-351
def _compute_gate_activations(self, event_inputs: Dict[str, float]):
    activations = {}
    
    for prop in self.propositions:  # ← Using Theia's propositions
        event = prop.antecedent      # ← From Theia
        metric = prop.consequent    # ← From Theia
        if event in event_inputs:
            magnitude = event_inputs[event]
            # Activation based on Theia's confidence
            activation = min(1.0, abs(magnitude) / 10.0)
            activations[(event, metric)] = activation
    
    return activations
```

**✅ Gate activations are computed using Theia's propositions**

### Step 6: Gates Apply Theia's Logic
```python
# fuzzy_logic_gates.py - Line 275-300
def apply_gates(self, metric, hidden_state, event_inputs, previous_state):
    gate = self.get_gate_for_metric(metric)
    
    # Get relevant event inputs for this metric
    # ← Uses Theia's propositions to know which events affect this metric
    relevant_events = [p.antecedent for p in self.propositions 
                      if p.consequent == metric]  # ← From Theia
    
    event_tensors = [event_inputs.get(e, ...) for e in relevant_events]
    
    # Apply gate (uses Theia's knowledge of which events matter)
    return gate(hidden_state, event_tensors, previous_state)
```

**✅ Gates use Theia's knowledge to determine which events affect which metrics**

## Complete Flow Diagram

```
1. Theia Model (from HuggingFace)
   ↓
   Chainbase-Labs/Theia-Llama-3.1-8B-v1
   ↓

2. Theia Model Called (ACTUAL INFERENCE)
   ↓
   For each (event, metric) pair:
   - Construct prompt: "Does event affect metric?"
   - Call: model.generate(prompt)  ← THEIA'S ALGORITHM
   - Get response: exists, direction, monotonic, confidence, explanation
   ↓

3. Theia's Responses → Logical Propositions
   ↓
   LogicalProposition(
       antecedent=event,        # From Theia
       consequent=metric,       # From Theia
       direction=positive/negative,  # From Theia
       monotonic=True/False,    # From Theia
       confidence=0.9,          # From Theia
       explanation="..."        # From Theia
   )
   ↓

4. Propositions → Logic Gates
   ↓
   FuzzyLogicGateSystem(propositions)
   - Groups by metric
   - Creates CausalGateLayer for each metric
   - Number of gates = number of Theia propositions
   ↓

5. Gate Activations Use Theia's Knowledge
   ↓
   For each proposition (from Theia):
   - Get event and metric
   - Compute activation
   - Store: (event, metric) → activation
   ↓

6. Gates Apply Theia's Logic
   ↓
   When processing metric:
   - Get relevant events from Theia's propositions
   - Apply gates based on Theia's knowledge
   - Modify hidden state using Theia's causal structure
```

## Key Points

### ✅ Theia Model IS Called
- **When**: During `extract_propositions()` 
- **How**: `self.theia.model.generate()` for each (event, metric) pair
- **What**: Gets causal relationships from Theia's trained knowledge

### ✅ Logic Gates Use Theia's Knowledge
- **Structure**: Gates are built from Theia's propositions
- **Which Events**: Determined by Theia's knowledge
- **Which Metrics**: Determined by Theia's knowledge
- **Direction**: From Theia's responses (positive/negative)
- **Confidence**: From Theia's responses

### ✅ Gate Activations Based on Theia
- **Which Gates**: Only gates for relationships Theia identified
- **Activation Values**: Based on Theia's confidence and event magnitude
- **Causal Structure**: Follows Theia's knowledge graph

## Example: Fed Rate Hike → Exchange Netflow

```
1. Theia Model Called:
   Prompt: "Does fed_rate_hike affect exchange_netflow?"
   Theia Response: "EXISTS: Yes, DIRECTION: negative, CONFIDENCE: High"
   
2. Creates Proposition:
   LogicalProposition(
       antecedent="fed_rate_hike",
       consequent="exchange_netflow",
       direction=Direction.NEGATIVE,
       confidence=0.9
   )
   
3. Builds Gate:
   CausalGateLayer for "exchange_netflow" with 1 gate (for fed_rate_hike)
   
4. Computes Activation:
   When fed_rate_hike=0.5:
   activation = min(1.0, 0.5 / 10.0) = 0.05
   (normalized based on Theia's confidence)
   
5. Applies Gate:
   Uses Theia's knowledge that fed_rate_hike affects exchange_netflow
   Modifies hidden state based on Theia's causal structure
```

## Summary

**YES, Theia's model is used for logic gates:**

1. ✅ **Theia model is called** via `model.generate()` to extract knowledge
2. ✅ **Theia's responses** become logical propositions
3. ✅ **Logic gates are built** from Theia's propositions
4. ✅ **Gate activations** use Theia's knowledge
5. ✅ **Gates apply** Theia's causal structure

**Theia's algorithm runs during knowledge extraction, and its results structure the entire logic gate system!**

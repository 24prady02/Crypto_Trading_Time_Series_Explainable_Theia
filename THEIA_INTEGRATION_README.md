# Theia D²ORA Integration Guide

## Overview

This integration connects **Theia's D²ORA crypto-oriented parameter matrix** with your **DML-LSTM causal trading system** using **fuzzy logic gates**. This creates a neuro-symbolic architecture that combines:

1. **Implicit Knowledge** (Theia's trained model)
2. **Explicit Logic** (Extracted propositional rules)
3. **Quantitative Causal Effects** (Constrained DML)
4. **Temporal Predictions** (Gated LSTM)
5. **Full Explainability** (Traced causal pathways)

## Architecture Flow

```
                    +---------------------+
                    |   D²ORA Knowledge   |
                    |   (Theia Model)     |
                    +----------+----------+
                               |
                               v
                    +---------------------+
                    | Logic Extractor      |
                    | (probing + inference)|
                    +----------+----------+
                               |
                               |  Logical propositions:
                               |  - Existence (E → M)
                               |  - Direction (+ / -)
                               |  - Monotonicity
                               v
                    +---------------------+
                    | Fuzzy Gate Generator |
                    | (differentiable gates)|
                    +----------+----------+
                               |
          +--------------------+---------------------+
          |                                          |
          v                                          v
+---------------------+                    +---------------------+
| Constrained DML      |                    |  Gated LSTM         |
| - sign constraints   |                    | - gate layers       |
| - monotonicity reg  |                    | - causal pathways   |
+----------+----------+                    +----------+----------+
           |                                          |
           +--------------------+---------------------+
                                |
                                v
                    +---------------------+
                    |  Combined Predictor  |
                    | (uses DML θ & LSTM   |
                    |  with gates)         |
                    +----------+----------+
                                |
                    +-----------v-----------+
                    |  Explainability Engine |
                    | - trace active gates    |
                    | - display θ contributions|
                    | - generate text         |
                    +-------------------------+
```

## Installation

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Key new dependencies:
- `transformers>=4.35.0` - HuggingFace transformers for Theia
- `accelerate>=0.24.1` - Model acceleration
- `bitsandbytes>=0.41.3` - 8-bit quantization (optional, for GPU)
- `peft>=0.6.0` - Parameter-efficient fine-tuning

### 2. Download Theia Model

The model will be automatically downloaded from HuggingFace on first use:
- Model: `Chainbase-Labs/Theia-Llama-3.1-8B-v1`
- Link: https://huggingface.co/Chainbase-Labs/Theia-Llama-3.1-8B-v1

**Note:** The model is ~16GB. Ensure sufficient disk space and memory.

## Usage

### Basic Usage

```python
from integrated_theia_system import IntegratedTheiaSystem

# Initialize system
system = IntegratedTheiaSystem(
    theia_model_name="Chainbase-Labs/Theia-Llama-3.1-8B-v1",
    device="cuda",  # or "cpu"
    load_theia=True
)

# Define events and metrics
events = ['fed_rate_hike', 'bitcoin_halving', 'regulatory_news']
metrics = ['exchange_netflow', 'active_addresses', 'next_1d_return']

# Extract knowledge from Theia
knowledge_graph = system.extract_knowledge(
    events=events,
    metrics=metrics,
    context="Cryptocurrency market analysis",
    min_confidence=0.6
)

# Estimate causal effects with constraints
dml_results = system.estimate_causal_effects(
    df=your_dataframe,
    features=feature_list,
    events=events,
    metrics=metrics
)

# Build and train gated LSTM
system.build_gated_lstm(input_size=20, output_size=1)
system.train_predictor(X_train, y_train, epochs=50)

# Make predictions with explanations
event_inputs = {
    'fed_rate_hike': 0.5,
    'bitcoin_halving': 0.0,
    'regulatory_news': 1.0
}

results = system.predict_with_explanation(
    X_test,
    event_inputs,
    target_metrics=metrics,
    top_k=5
)

# Print explanation
print(results['full_report'])
```

### Complete Pipeline

```python
# Run everything at once
results = system.run_complete_pipeline(
    df=df,
    events=events,
    metrics=metrics,
    features=features,
    X_train=X_train,
    y_train=y_train,
    X_test=X_test,
    event_inputs=event_inputs,
    context="Your context here"
)
```

## Components

### 1. Theia Integration (`theia_integration.py`)

Loads and interfaces with Theia model:
- `TheiaKnowledgeExtractor`: Main interface class
- `probe_causal_relationship()`: Probe for causal relationships
- `extract_knowledge_graph()`: Extract complete knowledge graph

### 2. Logic Extraction (`logic_extraction.py`)

Converts implicit knowledge to explicit logic:
- `LogicExtractor`: Extracts logical propositions
- `LogicalProposition`: Represents a causal rule
- `get_constraints_for_dml()`: Generate DML constraints

### 3. Fuzzy Logic Gates (`fuzzy_logic_gates.py`)

Differentiable fuzzy logic modules:
- `FuzzyAND`, `FuzzyOR`: Basic gates
- `FuzzyImplication`: Causal implication gate
- `CausalGateLayer`: Layer of gates for a metric
- `FuzzyLogicGateSystem`: Complete gate system

### 4. Constrained DML (`constrained_dml.py`)

DML with logic constraints:
- `ConstrainedDML`: Main estimator
- `estimate_with_constraints()`: Estimate with sign/monotonicity constraints
- Enforces logical rules in quantitative estimation

### 5. Gated LSTM (`gated_lstm.py`)

LSTM with embedded gates:
- `GatedLSTMCell`: LSTM cell with gates
- `GatedLSTM`: Multi-layer gated LSTM
- `GatedLSTMPredictor`: Complete prediction system

### 6. Explainability Engine (`explainability_engine.py`)

Generates explanations:
- `ExplainabilityEngine`: Main engine
- `explain_prediction()`: Generate explanation for a prediction
- Traces through gates and DML coefficients

### 7. Integrated System (`integrated_theia_system.py`)

Complete integration:
- `IntegratedTheiaSystem`: Main system class
- `run_complete_pipeline()`: Run everything end-to-end

## Example Output

```
================================================================================
CAUSAL PREDICTION EXPLANATION REPORT
================================================================================

📊 Prediction for next_1d_return: -0.0234
--------------------------------------------------------------------------------
The 'fed_rate_hike' logic gate was activated (strongly, activation: 0.85), 
implying a positive causal link. Additional contributing factors include: 
regulatory_news.

Quantitative Breakdown:
Total Estimated Effect: -0.0234

Top Contributing Factors:
1. fed_rate_hike: Contribution = -0.0150 (DML effect: -0.0300, Magnitude: 0.50)
2. regulatory_news: Contribution = -0.0084 (DML effect: -0.0084, Magnitude: 1.00)
```

## Testing Without Theia Model

For testing without downloading the large model:

```python
system = IntegratedTheiaSystem(load_theia=False)
```

This uses mock knowledge extraction for development and testing.

## Performance Considerations

1. **Memory**: Theia model requires ~16GB RAM (or 8GB with 8-bit quantization)
2. **GPU**: Recommended for faster inference (CUDA)
3. **Caching**: Model is cached after first download
4. **Batch Processing**: Use `batch_probe_relationships()` for multiple queries

## Troubleshooting

### Model Download Issues
- Check internet connection
- Ensure sufficient disk space (~20GB)
- Verify HuggingFace access

### Memory Issues
- Use `load_in_8bit=True` (default)
- Reduce batch size
- Use CPU if GPU memory insufficient

### Import Errors
- Ensure all dependencies installed: `pip install -r requirements.txt`
- Check PyTorch version compatibility

## References

- **Theia Model**: https://huggingface.co/Chainbase-Labs/Theia-Llama-3.1-8B-v1
- **DoRA Algorithm**: Liu et al., 2024 (arXiv:2402.09353)
- **DML Framework**: Chernozhukov et al., 2018

## Next Steps

1. **Fine-tune Theia**: Further fine-tune on your specific data
2. **Custom Gates**: Design domain-specific gate architectures
3. **Multi-task Learning**: Predict multiple metrics simultaneously
4. **Real-time Integration**: Connect to live data streams

## Support

For issues or questions:
1. Check logs for detailed error messages
2. Review component documentation
3. Test with `demo_theia_integration.py`

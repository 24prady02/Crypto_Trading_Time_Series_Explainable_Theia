# Complete Flow Example Output

## 🔄 Complete Flow Execution

### Flow Steps:
1. **Theia Model Loads** from HuggingFace
2. **Theia Extracts Knowledge** (events → on-chain metrics)
3. **Logic Gates Built** from Theia's propositions
4. **DML Runs** with Theia constraints
5. **Gates Modify DML** effects
6. **Predictions Generated** with simple explanations

## 📊 Example Output

```
================================================================================
PREDICTION REPORT
================================================================================

Generated: 2024-01-15 14:30:00

================================================================================
METRIC: EXCHANGE_NETFLOW
================================================================================

PREDICTIONS:
--------------------------------------------------------------------------------
I predict the fed_rate_hike will affect exchange_netflow by decreasing it by 13.05%. 
I expect exchange_netflow to go ↓ accordingly.

I predict the dxy_increase will affect exchange_netflow by decreasing it by 8.32%. 
I expect exchange_netflow to go ↓ accordingly.

I predict the vix_spike will affect exchange_netflow by decreasing it by 5.21%. 
I expect exchange_netflow to go ↓ accordingly.

Impact Breakdown:
  • fed_rate_hike: ↓ decreases by 13.05%
  • dxy_increase: ↓ decreases by 8.32%
  • vix_spike: ↓ decreases by 5.21%

================================================================================
METRIC: ACTIVE_ADDRESSES
================================================================================

PREDICTIONS:
--------------------------------------------------------------------------------
I predict the fed_rate_hike will affect active_addresses by decreasing it by 7.45%. 
I expect active_addresses to go ↓ accordingly.

I predict the regulatory_news will affect active_addresses by decreasing it by 3.21%. 
I expect active_addresses to go ↓ accordingly.

Impact Breakdown:
  • fed_rate_hike: ↓ decreases by 7.45%
  • regulatory_news: ↓ decreases by 3.21%

================================================================================
METRIC: HASH_RATE
================================================================================

PREDICTIONS:
--------------------------------------------------------------------------------
I predict the fed_rate_hike will affect hash_rate by decreasing it by 6.50%. 
I expect hash_rate to go ↓ accordingly.

Impact Breakdown:
  • fed_rate_hike: ↓ decreases by 6.50%

================================================================================
END OF REPORT
================================================================================
```

## 🔍 How Each Step Works

### Step 1: Theia Model Called
```
Theia Model: Chainbase-Labs/Theia-Llama-3.1-8B-v1
  ↓
For each (event, metric) pair:
  - Prompt: "Does fed_rate_hike affect exchange_netflow?"
  - Theia Response: "EXISTS: Yes, DIRECTION: negative, CONFIDENCE: High"
  ↓
Creates: LogicalProposition(fed_rate_hike → exchange_netflow, negative, 0.9)
```

### Step 2: Logic Gates Built
```
From Theia's Propositions:
  - fed_rate_hike → exchange_netflow
  - dxy_increase → exchange_netflow
  - vix_spike → exchange_netflow
  ↓
Creates: CausalGateLayer for "exchange_netflow" with 3 gates
```

### Step 3: DML Runs
```
ConstrainedDML.estimate_with_constraints()
  ↓
Base Effect: θ = -0.15 (negative)
  ↓
Applies Theia constraints (sign: negative, monotonic: true)
  ↓
Returns: base_effect = -0.15
```

### Step 4: Gate Activation
```
Event: fed_rate_hike = 0.5
  ↓
Gate Activation: G = 0.87 (strong activation)
  ↓
Calculation: G = event_magnitude × relationship_strength
```

### Step 5: Gate Modifies DML
```
Modified Effect = base_effect × gate_activation
                = -0.15 × 0.87
                = -0.1305
```

### Step 6: Simple Prediction Generated
```
"I predict the fed_rate_hike will affect exchange_netflow by decreasing it by 13.05%. 
 I expect exchange_netflow to go ↓ accordingly."
```

## 📋 Complete Flow Summary

```
1. Theia Model Loads
   ✅ Model: Chainbase-Labs/Theia-Llama-3.1-8B-v1
   ✅ Device: cpu/cuda
   ✅ Status: Loaded

2. Theia Extracts Knowledge
   ✅ Events: 4 (fed_rate_hike, dxy_increase, vix_spike, regulatory_news)
   ✅ Metrics: 5 (exchange_netflow, active_addresses, hash_rate, mvrvt_ratio, sopr)
   ✅ Propositions: 12 (from Theia's model.generate() calls)

3. Logic Gates Built
   ✅ Gate System: FuzzyLogicGateSystem
   ✅ Gates Created: 5 (one per metric)
   ✅ Total Gates: 12 (one per proposition)

4. DML Runs with Constraints
   ✅ Base DML: ConstrainedDML
   ✅ Constraints: From Theia (sign, monotonicity)
   ✅ Relationships: 12 estimated

5. Gates Modify Effects
   ✅ Gate Activations: 12 calculated
   ✅ Modified Effects: 12 generated
   ✅ Formula: modified = base × gate_activation

6. Predictions Generated
   ✅ Predictions: 12 simple explanations
   ✅ Format: "I predict X will affect Y by Z%"
   ✅ Direction: ↑ or ↓ indicators
```

## 🎯 To Run the Flow

### Option 1: Complete Flow Demo
```bash
python run_complete_flow.py
```

### Option 2: Live Predictions
```bash
python run_live_predictions_flow.py
```

### Option 3: Using Trading System
```python
from trading_system import UnifiedCryptoStablecoinTradingSystem
from config import Config, TheiaConfig

theia_config = TheiaConfig(enabled=True, ...)
config = Config()
config.theia_config = theia_config

system = UnifiedCryptoStablecoinTradingSystem(config=config)
results = system.run_complete_analysis(...)
```

## 📊 Output Files

After running, you'll get:
- `PREDICTIONS_YYYYMMDD_HHMMSS.txt` - Text report with predictions
- `PREDICTIONS_YYYYMMDD_HHMMSS.json` - JSON with all data
- `LIVE_PREDICTIONS_YYYYMMDD_HHMMSS.txt` - Live prediction report
- `LIVE_PREDICTIONS_YYYYMMDD_HHMMSS.json` - Live prediction JSON

All files saved in `output/` directory.

## ✅ Flow Verification

The complete flow:
1. ✅ Loads Theia from HuggingFace source
2. ✅ Calls Theia's model.generate() for each relationship
3. ✅ Builds gates from Theia's propositions
4. ✅ Runs your DML with Theia constraints
5. ✅ Modifies effects with gate activations
6. ✅ Generates simple predictions

**The system is ready to run!** 🎉

# Theia-Integrated System Quick Start Guide

## 🚀 Quick Start

### Run the System (Theia Required)

```bash
python run_complete_theia_system.py
```

This will:
1. Load Theia model from HuggingFace (`Chainbase-Labs/Theia-Llama-3.1-8B-v1`)
2. Extract causal knowledge from Theia (with reasoning for each relationship)
3. Build fuzzy logic gates from Theia's propositions
4. Run DML with gate activations (using Theia's constraints)
5. Generate predictions (with Theia's explanations)

**Note**: First run will download the Theia model (~16GB), which may take time.

**⚠️ IMPORTANT**: Theia is REQUIRED - no mock mode available.
Theia provides essential domain knowledge that links crypto components to real-world events.
Without Theia, we cannot understand WHY relationships exist (causal reasoning).

---

## 📋 Prerequisites

### Required Python Packages

```bash
pip install torch transformers pandas numpy scikit-learn
```

### Optional (for GPU acceleration)

```bash
pip install accelerate bitsandbytes
```

Then set `DEVICE = "cuda"` in the script.

---

## 🔧 Configuration

Edit these variables in `run_complete_theia_system.py`:

```python
DEVICE = "cpu"      # "cpu" or "cuda" (if GPU available)
# NOTE: Theia is ALWAYS required - no option to skip
# Theia provides essential domain knowledge linking crypto components to real-world events
```

### Events and Metrics

Default events:
- `fed_rate_hike`
- `dxy_increase`
- `vix_spike`
- `regulatory_news`

Default metrics:
- `exchange_netflow`
- `active_addresses`
- `hash_rate`
- `mvrvt_ratio`
- `sopr`

You can modify these in the `main()` function.

---

## 📊 Output

The system generates:

1. **Console Output**: Real-time progress and final report
2. **JSON File**: `output/THEIA_PREDICTIONS_YYYYMMDD_HHMMSS.json`
   - All predictions with metadata
   - Gate activations
   - Event inputs
3. **Text Report**: `output/THEIA_PREDICTIONS_YYYYMMDD_HHMMSS.txt`
   - Human-readable prediction report

---

## 📝 Example Output

```
================================================================================
PREDICTION REPORT
================================================================================

METRIC: EXCHANGE_NETFLOW
================================================================================

PREDICTIONS:
--------------------------------------------------------------------------------
I predict the fed_rate_hike will affect exchange_netflow by decreasing it by 13.05%. 
I expect exchange_netflow to go DOWN accordingly.

Impact Breakdown:
  • fed_rate_hike: DOWN decrease by 13.05%
  • dxy_increase: DOWN decrease by 13.05%
```

---

## 🔍 Understanding the Flow

1. **Theia Knowledge Extraction** (REQUIRED)
   - Theia model probes causal relationships
   - Provides reasoning for WHY each relationship exists
   - Links crypto components to real-world events
   - Extracts logical propositions (event → metric)
   - Gets direction, monotonicity, confidence, and explanations

2. **Logic Gates**
   - Builds fuzzy logic gates from Theia's propositions
   - Implements Theia's causal reasoning
   - One gate layer per metric
   - Gates control how events affect metrics based on Theia's knowledge

3. **DML Estimation**
   - Runs Double Machine Learning with Theia constraints
   - Uses Theia's sign and monotonicity constraints
   - Estimates base causal effects
   - Theia's reasoning ensures logical consistency

4. **Gate Activation**
   - Calculates gate activations from event magnitudes
   - Modifies DML effects: `modified_effect = base_effect × gate_activation`
   - Gates implement Theia's reasoning about relationship strength

5. **Predictions**
   - Generates simple, explainable predictions
   - Includes Theia's reasoning for WHY the relationship exists
   - Shows impact percentages and directions
   - Each prediction links back to Theia's domain knowledge

---

## 🐛 Troubleshooting

### Theia Model Fails to Load

**Error**: `Failed to load Theia model` or `CRITICAL: Theia model failed to load`

**Solution**: 
- Check internet connection (needs to download from HuggingFace)
- Check available disk space (~16GB needed)
- Install dependencies: `pip install torch transformers accelerate bitsandbytes`
- For GPU: `pip install torch --index-url https://download.pytorch.org/whl/cu118`
- **Note**: Theia is REQUIRED - cannot proceed without it

### Out of Memory

**Error**: `CUDA out of memory` or `RuntimeError: out of memory`

**Solution**:
- Use `DEVICE = "cpu"` instead of "cuda"
- Set `load_in_8bit=True` (already default)
- Reduce number of events/metrics

### Missing Dependencies

**Error**: `ModuleNotFoundError`

**Solution**:
```bash
pip install -r requirements.txt
```

---

## 📚 Related Files

- `theia_integration.py` - Theia model interface
- `logic_extraction.py` - Converts Theia responses to propositions
- `fuzzy_logic_gates.py` - Logic gate implementation
- `constrained_dml.py` - DML with constraints
- `gate_activated_dml.py` - Gate-activated DML
- `integrated_theia_system.py` - Complete integration class

---

## 🎯 Next Steps

1. **Customize Events/Metrics**: Edit the lists in `main()`
2. **Use Real Data**: Replace `create_sample_market_data()` with real data collection
3. **Add More Features**: Extend the system with additional components
4. **Production Deployment**: Add error handling, logging, monitoring

---

## 📞 Support

For issues or questions:
1. Check the logs in `theia_system.log`
2. Review error messages in console output
3. Check `COMPLETE_FLOW_SUMMARY.md` for flow details

---

**Happy Trading! 🚀**

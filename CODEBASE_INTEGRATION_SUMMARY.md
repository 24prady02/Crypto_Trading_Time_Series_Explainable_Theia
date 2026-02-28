# Codebase Integration Summary - Theia D²ORA

## ✅ Integration Complete

Your complete codebase has been updated to integrate **Theia D²ORA** throughout the trading system.

## 📝 Files Modified

### 1. **`config.py`** ✅
- Added `TheiaConfig` dataclass with comprehensive settings:
  - Model configuration (model_name, device, quantization)
  - Logic extraction settings (min_confidence, enable_logic_extraction)
  - Constrained DML settings (use_constrained_dml, constraint weights)
  - Gated LSTM settings (use_gated_lstm, gate parameters)
  - Explainability settings (enable_explanations, top_k_factors)
  - Event and metric definitions
- Updated `Config` class to include `theia` configuration
- Added Theia config to save/load functionality

### 2. **`trading_system.py`** ✅
- Updated `UnifiedCryptoStablecoinTradingSystem.__init__()`:
  - Added `theia_config` and `enable_theia` parameters
  - Integrated `IntegratedTheiaSystem` initialization
  - Graceful fallback if Theia fails to load
- Updated `run_causal_analysis()`:
  - **Step 1**: Extract knowledge from Theia D²ORA
  - **Step 2**: Get logical constraints for DML
  - **Step 3**: Use constrained DML if enabled
  - **Step 4**: Fallback to standard DML if Theia unavailable
- Added `_convert_dml_results_to_effects()`:
  - Converts constrained DML results to expected format
- Added `_extract_event_inputs_from_data()`:
  - Extracts current event magnitudes for Theia explanations
- Updated `run_complete_analysis()`:
  - Added Theia explanation generation step
  - Integrated Theia explanations into report
- Updated `_generate_comprehensive_report()`:
  - Added `theia_explanations` parameter
  - Added Theia status to causal_analysis_summary
  - Includes Theia explanations in final report

### 3. **`main.py`** ✅
- Added Theia imports:
  - `TheiaConfig` from config
  - `config` global instance
- Updated system initialization:
  - Uses global Theia config
  - Enables Theia integration by default (if configured)

## 🔄 Integration Flow

```
┌─────────────────────────────────────────────────────────┐
│         UnifiedCryptoStablecoinTradingSystem             │
│                                                          │
│  1. Initialize with TheiaConfig                         │
│     ↓                                                    │
│  2. Load Theia D²ORA System (if enabled)               │
│     ↓                                                    │
│  3. run_complete_analysis()                             │
│     ├─ build_datasets()                                 │
│     ├─ run_causal_analysis()                            │
│     │   ├─ Extract Theia Knowledge                     │
│     │   ├─ Get Logical Constraints                     │
│     │   ├─ Run Constrained DML (if enabled)           │
│     │   └─ Fallback to Standard DML                    │
│     ├─ generate_signals()                              │
│     ├─ optimize_portfolios()                            │
│     └─ Generate Report (with Theia explanations)        │
└─────────────────────────────────────────────────────────┘
```

## 🎯 Key Features Integrated

### 1. **Automatic Theia Integration**
- System automatically initializes Theia if enabled in config
- Graceful fallback if Theia unavailable
- No breaking changes to existing code

### 2. **Constrained DML**
- Uses Theia-extracted logical constraints
- Enforces sign and monotonicity constraints
- Maintains backward compatibility

### 3. **Enhanced Explanations**
- Theia explanations integrated into reports
- Combines qualitative (logic gates) and quantitative (DML) explanations
- Full causal pathway tracing

### 4. **Configuration-Driven**
- All Theia settings in `config.py`
- Easy to enable/disable
- Environment variable support

## 📊 Usage Examples

### Basic Usage (Theia Enabled)
```python
from trading_system import UnifiedCryptoStablecoinTradingSystem
from config import CryptoMarketConfig, CryptoCausalConfig, config

# System automatically uses Theia if enabled in config
trading_system = UnifiedCryptoStablecoinTradingSystem(
    crypto_config=CryptoMarketConfig(...),
    crypto_causal_config=CryptoCausalConfig(...)
)

# Run analysis (Theia integrated automatically)
results = trading_system.run_complete_analysis(
    crypto_symbols=['BTC', 'ETH'],
    stablecoin_symbols=['USDT', 'USDC']
)

# Results include Theia explanations
print(results['report']['theia_explanations'])
```

### Disable Theia
```python
# Option 1: Via config
config.theia.enable_logic_extraction = False

# Option 2: Via constructor
trading_system = UnifiedCryptoStablecoinTradingSystem(
    ...,
    enable_theia=False
)
```

### Custom Theia Config
```python
from config import TheiaConfig

custom_theia = TheiaConfig(
    model_name="Chainbase-Labs/Theia-Llama-3.1-8B-v1",
    device="cuda",
    min_confidence=0.7,
    use_constrained_dml=True,
    enable_explanations=True
)

trading_system = UnifiedCryptoStablecoinTradingSystem(
    ...,
    theia_config=custom_theia
)
```

## 🔧 Configuration Options

All in `config.py` → `TheiaConfig`:

| Option | Default | Description |
|--------|---------|-------------|
| `model_name` | "Chainbase-Labs/Theia-Llama-3.1-8B-v1" | Theia model identifier |
| `device` | "auto" | Device ("auto", "cuda", "cpu") |
| `load_in_8bit` | True | Use 8-bit quantization |
| `min_confidence` | 0.6 | Minimum confidence for logic extraction |
| `enable_logic_extraction` | True | Enable Theia knowledge extraction |
| `use_constrained_dml` | True | Use constrained DML |
| `constraint_weight` | 1.0 | Weight for constraint violations |
| `monotonicity_weight` | 0.5 | Weight for monotonicity regularization |
| `use_gated_lstm` | True | Use gated LSTM (future feature) |
| `enable_explanations` | True | Generate Theia explanations |
| `top_k_factors` | 5 | Top factors in explanations |

## 📈 What's Enhanced

### Before Integration
- Standard DML causal estimation
- No logic-based constraints
- Limited explainability

### After Integration
- ✅ Theia D²ORA knowledge extraction
- ✅ Logic-constrained DML estimation
- ✅ Enhanced explainability with causal pathways
- ✅ Neuro-symbolic architecture
- ✅ Full backward compatibility

## 🚀 Next Steps

1. **Test Integration**:
   ```bash
   python main.py
   ```

2. **Check Theia Status**:
   - Look for "✅ Theia D²ORA system initialized" in logs
   - Check `results['report']['causal_analysis_summary']['theia_enabled']`

3. **Review Explanations**:
   - Check `results['report']['theia_explanations']`
   - Verify causal pathways are traced

4. **Customize**:
   - Adjust `config.theia` settings
   - Add custom events/metrics
   - Fine-tune constraint weights

## ⚠️ Important Notes

1. **Model Download**: First run will download ~16GB Theia model
2. **Memory**: Requires ~16GB RAM (or 8GB with 8-bit quantization)
3. **GPU**: Recommended for faster inference
4. **Fallback**: System works without Theia if unavailable

## 📚 Related Files

- **`theia_integration.py`**: Theia model interface
- **`logic_extraction.py`**: Logic extraction from Theia
- **`constrained_dml.py`**: Constrained DML implementation
- **`gated_lstm.py`**: Gated LSTM (future)
- **`explainability_engine.py`**: Explanation generation
- **`integrated_theia_system.py`**: Complete Theia system
- **`THEIA_INTEGRATION_README.md`**: Detailed Theia guide

## ✅ Status

- ✅ Configuration integrated
- ✅ Trading system updated
- ✅ Main entry point updated
- ✅ Backward compatibility maintained
- ✅ Error handling implemented
- ✅ Documentation updated

**The codebase is now fully integrated with Theia D²ORA!** 🎉

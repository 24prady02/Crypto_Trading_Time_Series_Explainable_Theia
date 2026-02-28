# Example Output - Theia D²ORA Integrated System

## 📊 Console Output During Execution

```
================================================================================
🚀 Running Unified Crypto & Stablecoin Trading System...
================================================================================

2024-01-15 10:30:15 - INFO - Unified Crypto & Stablecoin Trading System initialized
2024-01-15 10:30:15 - INFO - ✅ Theia D²ORA system initialized
2024-01-15 10:30:16 - INFO - Loading Theia model: Chainbase-Labs/Theia-Llama-3.1-8B-v1
2024-01-15 10:30:45 - INFO - ✅ Theia model loaded successfully on cuda

================================================================================
Step 1: Data collection
================================================================================
2024-01-15 10:30:46 - INFO - Fetching price data for BTC...
2024-01-15 10:30:48 - INFO - Successfully fetched 730 days of data for BTC
2024-01-15 10:30:48 - INFO - Fetching on-chain data for BTC...
2024-01-15 10:30:50 - INFO - On-chain data: 730 rows
2024-01-15 10:30:50 - INFO - Successfully built crypto dataset for BTC
2024-01-15 10:30:51 - INFO - Successfully built crypto dataset for ETH
2024-01-15 10:30:52 - INFO - Successfully built datasets for 2 crypto and 2 stablecoin assets

================================================================================
Step 2: Causal analysis
================================================================================
2024-01-15 10:30:53 - INFO - Extracting knowledge from Theia D²ORA...
2024-01-15 10:30:53 - INFO - Extracting logical propositions: 6 events × 7 metrics
2024-01-15 10:31:15 - INFO - ✅ Extracted 12 logical propositions
2024-01-15 10:31:15 - INFO - ✅ Extracted 12 logical constraints from Theia
2024-01-15 10:31:15 - INFO - Running crypto causal analysis...
2024-01-15 10:31:16 - INFO - Using constrained DML with Theia constraints
2024-01-15 10:31:25 - INFO - ✅ Estimated 18 causal effects

================================================================================
Step 2.5: Generating Theia explanations...
================================================================================
2024-01-15 10:31:26 - INFO - ✅ Theia explanations generated

================================================================================
Step 3: Signal generation
================================================================================
2024-01-15 10:31:27 - INFO - Generating crypto signals...
2024-01-15 10:31:28 - INFO - Generated signals for BTC
2024-01-15 10:31:28 - INFO - Generated signals for ETH

================================================================================
Step 4: Portfolio optimization
================================================================================
2024-01-15 10:31:29 - INFO - Optimizing crypto portfolio...
2024-01-15 10:31:30 - INFO - ✅ Portfolio optimization complete

================================================================================
Step 5: Generating comprehensive report
================================================================================
2024-01-15 10:31:31 - INFO - ✅ Analysis complete!
```

---

## 📋 Results Dictionary Structure

```python
results = {
    'status': 'success',
    
    'datasets': {
        'crypto': {
            'BTC': DataFrame,  # 730 rows × 45 columns
            'ETH': DataFrame    # 730 rows × 45 columns
        },
        'stablecoin': {
            'USDT': DataFrame,
            'USDC': DataFrame
        }
    },
    
    'causal_analysis': {
        'crypto': {
            'BTC': {
                'exchange_flows': {
                    'exchange_netflow': {
                        'effect': 0.15,
                        'ci_lower': 0.12,
                        'ci_upper': 0.18,
                        'p_value': 0.001,
                        'constraints_applied': True  # ← Theia constraint applied!
                    },
                    'sopr': {
                        'effect': 0.08,
                        'ci_lower': 0.05,
                        'ci_upper': 0.11,
                        'p_value': 0.02,
                        'constraints_applied': True
                    }
                },
                'network_health': {
                    'active_addresses': {
                        'effect': 0.12,
                        'ci_lower': 0.09,
                        'ci_upper': 0.15,
                        'p_value': 0.003,
                        'constraints_applied': True
                    }
                }
            },
            'ETH': { ... }
        },
        'stablecoin': { ... },
        
        # Theia-specific results
        'theia_knowledge': {
            'events': ['fed_rate_hike', 'bitcoin_halving', 'regulatory_news', ...],
            'metrics': ['exchange_netflow', 'active_addresses', 'next_1d_return', ...],
            'relationships': {
                ('fed_rate_hike', 'exchange_netflow'): {
                    'exists': True,
                    'direction': 'positive',
                    'monotonic': True,
                    'confidence': 0.85,
                    'explanation': 'Federal Reserve rate hikes typically cause capital to flow out of exchanges as investors seek safer assets.'
                },
                ('bitcoin_halving', 'hash_rate'): {
                    'exists': True,
                    'direction': 'positive',
                    'monotonic': True,
                    'confidence': 0.90,
                    'explanation': 'Bitcoin halving events historically lead to increased hash rate as miners invest in more efficient equipment.'
                },
                ...
            },
            'summary': {
                'total_pairs': 42,
                'existing_relationships': 12,
                'positive_effects': 8,
                'negative_effects': 4,
                'monotonic_effects': 10
            }
        },
        
        'theia_constraints': {
            ('fed_rate_hike', 'exchange_netflow'): {
                'sign': 1,  # Must be positive
                'monotonic': True,
                'confidence': 0.85
            },
            ('regulatory_news', 'active_addresses'): {
                'sign': -1,  # Must be negative
                'monotonic': False,
                'confidence': 0.75
            },
            ...
        }
    },
    
    'signals': {
        'crypto': {
            'BTC': DataFrame with columns: ['signal', 'strength', 'confidence', 'timestamp'],
            'ETH': DataFrame
        },
        'stablecoin': { ... }
    },
    
    'portfolios': {
        'crypto': {
            'BTC': 0.45,  # 45% allocation
            'ETH': 0.35,  # 35% allocation
            'SOL': 0.20   # 20% allocation
        },
        'stablecoin': {
            'USDT': 0.60,
            'USDC': 0.40
        }
    },
    
    'report': {
        'data_summary': {
            'crypto_symbols': ['BTC', 'ETH'],
            'stablecoin_symbols': ['USDT', 'USDC'],
            'total_data_points': {
                'crypto': 1460,
                'stablecoin': 1460
            }
        },
        
        'causal_analysis_summary': {
            'crypto_relationships': 18,
            'stablecoin_relationships': 8,
            'strong_crypto_effects': 12,
            'strong_stablecoin_effects': 5,
            'theia_enabled': True,  # ← Theia status
            'theia_knowledge_extracted': True,
            'theia_constraints_applied': True
        },
        
        'signal_summary': {
            'crypto_signals': 2,
            'stablecoin_signals': 2
        },
        
        'portfolio_summary': {
            'crypto_allocation': {'BTC': 0.45, 'ETH': 0.35, 'SOL': 0.20},
            'stablecoin_allocation': {'USDT': 0.60, 'USDC': 0.40},
            'total_crypto_weight': 1.0,
            'total_stablecoin_weight': 1.0
        },
        
        'theia_explanations': """  # ← Full Theia explanation report
================================================================================
CAUSAL PREDICTION EXPLANATION REPORT
================================================================================

📊 Prediction for exchange_netflow: 1250.50
--------------------------------------------------------------------------------
The 'fed_rate_hike' logic gate was activated (strongly, activation: 0.87), 
implying a positive causal link. Additional contributing factors include: 
regulatory_news, bitcoin_halving.

Quantitative Breakdown:
Total Estimated Effect: 1250.50

Top Contributing Factors:
1. fed_rate_hike: Contribution = 850.30 (DML effect: 0.15, Magnitude: 0.50)
2. regulatory_news: Contribution = 250.20 (DML effect: -0.08, Magnitude: 1.00)
3. bitcoin_halving: Contribution = 150.00 (DML effect: 0.12, Magnitude: 0.00)

Causal Pathways:
- fed_rate_hike → exchange_netflow ↑ (monotonic) (conf: 0.85)
  Gate Activation: 0.87
  Explanation: Federal Reserve rate hikes cause capital to flow out of exchanges
  
- regulatory_news → exchange_netflow ↓ (conf: 0.75)
  Gate Activation: 0.65
  Explanation: Negative regulatory news reduces exchange activity

📊 Prediction for next_1d_return: -0.0234
--------------------------------------------------------------------------------
The 'fed_rate_hike' logic gate was activated (strongly, activation: 0.85), 
implying a negative causal link to returns. Additional contributing factors 
include: exchange_netflow.

Quantitative Breakdown:
Total Estimated Effect: -0.0234

Top Contributing Factors:
1. fed_rate_hike: Contribution = -0.0150 (DML effect: -0.0300, Magnitude: 0.50)
2. exchange_netflow: Contribution = -0.0084 (DML effect: -0.0084, Magnitude: 1.00)

Causal Pathways:
- fed_rate_hike → next_1d_return ↓ (monotonic) (conf: 0.90)
  Gate Activation: 0.85
  Explanation: Rate hikes negatively impact short-term crypto returns
  
- exchange_netflow → next_1d_return ↓ (conf: 0.80)
  Gate Activation: 0.72
  Explanation: Exchange outflows precede price declines

================================================================================
"""
    }
}
```

---

## 📝 Detailed Explanation Output Example

### Theia Knowledge Graph Summary

```
Extracted 12 Logical Propositions:

📊 exchange_netflow:
  • fed_rate_hike → ↑ (monotonic) (conf: 0.85)
  • regulatory_news → ↓ (conf: 0.75)
  • bitcoin_halving → ↑ (conf: 0.60)

📊 active_addresses:
  • regulatory_news → ↓ (conf: 0.80)
  • bitcoin_halving → ↑ (monotonic) (conf: 0.70)

📊 next_1d_return:
  • fed_rate_hike → ↓ (monotonic) (conf: 0.90)
  • exchange_netflow → ↓ (conf: 0.80)
  • active_addresses → ↑ (conf: 0.65)

📊 hash_rate:
  • bitcoin_halving → ↑ (monotonic) (conf: 0.95)
  • miner_revenue → ↑ (conf: 0.70)
```

### Constrained DML Results

```
Constrained DML Estimation Results:
====================================

Treatment: fed_rate_hike → Outcome: exchange_netflow
  Effect: 0.15 (CI: [0.12, 0.18])
  P-value: 0.001
  Constraints Applied: ✅
    - Sign constraint: +1 (enforced)
    - Monotonicity: True (enforced)
    - Constraint violation: 0.00

Treatment: regulatory_news → Outcome: active_addresses
  Effect: -0.08 (CI: [-0.12, -0.04])
  P-value: 0.02
  Constraints Applied: ✅
    - Sign constraint: -1 (enforced)
    - Monotonicity: False
    - Constraint violation: 0.00
```

### Full Report Output

```
================================================================================
COMPREHENSIVE TRADING SYSTEM ANALYSIS REPORT
================================================================================

Generated: 2024-01-15 10:31:31
Analysis Duration: 76.2 seconds

================================================================================
1. DATA SUMMARY
================================================================================

Crypto Assets Analyzed: 2
  - BTC: 730 data points
  - ETH: 730 data points

Stablecoin Assets Analyzed: 2
  - USDT: 730 data points
  - USDC: 730 data points

Total Data Points: 2,920

================================================================================
2. CAUSAL ANALYSIS SUMMARY
================================================================================

Crypto Causal Relationships: 18
Stablecoin Causal Relationships: 8

Strong Crypto Effects (|θ| > 0.05): 12
Strong Stablecoin Effects (|θ| > 0.01): 5

Theia D²ORA Integration:
  ✅ Theia Enabled: Yes
  ✅ Knowledge Extracted: Yes (12 relationships)
  ✅ Constraints Applied: Yes (12 constraints)
  ✅ Explanations Generated: Yes

Top Causal Effects (Crypto):
  1. fed_rate_hike → exchange_netflow: θ = 0.15 (p < 0.001) [Theia Constrained]
  2. bitcoin_halving → hash_rate: θ = 0.18 (p < 0.001) [Theia Constrained]
  3. exchange_netflow → next_1d_return: θ = -0.12 (p < 0.01) [Theia Constrained]
  4. regulatory_news → active_addresses: θ = -0.08 (p < 0.02) [Theia Constrained]

================================================================================
3. SIGNAL SUMMARY
================================================================================

Crypto Signals Generated: 2
  - BTC: 15 signals (8 BUY, 7 SELL)
  - ETH: 12 signals (6 BUY, 6 SELL)

Stablecoin Signals Generated: 2
  - USDT: 5 signals
  - USDC: 4 signals

================================================================================
4. PORTFOLIO OPTIMIZATION
================================================================================

Crypto Portfolio Allocation:
  BTC:  45.0% ($45,000)
  ETH:  35.0% ($35,000)
  SOL:  20.0% ($20,000)
  Total: 100.0%

Stablecoin Portfolio Allocation:
  USDT: 60.0% ($30,000)
  USDC: 40.0% ($20,000)
  Total: 100.0%

Expected Portfolio Metrics:
  - Expected Return: 18.5% (annualized)
  - Expected Volatility: 22.3%
  - Sharpe Ratio: 0.83
  - Max Drawdown: -15.2%

================================================================================
5. THEIA D²ORA EXPLANATIONS
================================================================================

[Full explanation report included - see 'theia_explanations' field above]

Key Insights from Theia:
  • Fed rate hikes strongly impact exchange flows (activation: 0.87)
  • Regulatory news negatively affects active addresses (activation: 0.65)
  • Bitcoin halving events positively influence hash rate (activation: 0.92)
  • Exchange netflow is a leading indicator for returns (activation: 0.78)

Causal Pathway Confidence:
  High Confidence (≥0.85): 5 pathways
  Medium Confidence (0.70-0.84): 4 pathways
  Low Confidence (0.60-0.69): 3 pathways

================================================================================
6. RECOMMENDATIONS
================================================================================

Based on Theia D²ORA Knowledge + Constrained DML Analysis:

1. PORTFOLIO ADJUSTMENT:
   - Increase BTC allocation if fed_rate_hike < 0.25 (current: 0.50)
   - Reduce exposure if regulatory_news = 1.0 (negative signal)

2. RISK MANAGEMENT:
   - Monitor exchange_netflow closely (strong predictor)
   - Watch for regulatory news events (high impact on addresses)

3. TIMING:
   - Optimal entry: When exchange_netflow < -500 (accumulation phase)
   - Exit signal: When exchange_netflow > 1000 (distribution phase)

================================================================================
END OF REPORT
================================================================================
```

---

## 🎯 Key Output Features

### 1. **Theia Status Indicators**
- `theia_enabled`: Boolean showing if Theia is active
- `theia_knowledge_extracted`: Whether knowledge was extracted
- `theia_constraints_applied`: Whether constraints were used in DML

### 2. **Enhanced Causal Results**
- Each causal effect shows `constraints_applied: True/False`
- Confidence intervals reflect constrained estimation
- P-values account for logical constraints

### 3. **Theia Explanations**
- **Qualitative**: Which logic gates were activated and why
- **Quantitative**: Precise DML contributions with magnitudes
- **Pathways**: Full causal chains from events to outcomes
- **Confidence**: Gate activation scores and relationship confidence

### 4. **Actionable Insights**
- Recommendations based on Theia knowledge
- Risk warnings based on active causal pathways
- Timing suggestions from gate activations

---

## 💻 How to Access Output

```python
# After running analysis
results = trading_system.run_complete_analysis(...)

# Check Theia status
print(f"Theia Enabled: {results['report']['causal_analysis_summary']['theia_enabled']}")

# View Theia knowledge
knowledge = results['causal_analysis']['theia_knowledge']
print(f"Relationships Found: {knowledge['summary']['existing_relationships']}")

# Read full explanations
explanations = results['report']['theia_explanations']
print(explanations)

# Check which constraints were applied
constraints = results['causal_analysis']['theia_constraints']
print(f"Constraints Applied: {len(constraints)}")

# View constrained DML results
for symbol, effects in results['causal_analysis']['crypto'].items():
    for relationship, effect_data in effects.items():
        if effect_data.get('constraints_applied'):
            print(f"{symbol}: {relationship} - Theia Constrained ✅")
```

---

## 📊 Visual Output (if using visualizations)

The system also generates HTML visualization files in the `visualizations/` folder:

- `decision_dashboard.html` - Interactive dashboard with:
  - Portfolio allocation charts
  - Active logic gates visualization
  - Causal pathway diagrams
  - DML coefficient heatmaps
  - Gate activation timelines

---

This output format provides **complete transparency** into:
1. ✅ What Theia learned (knowledge graph)
2. ✅ How it constrained estimation (constraints applied)
3. ✅ Why predictions were made (gate activations)
4. ✅ How much each factor contributed (DML coefficients)
5. ✅ What actions to take (recommendations)

The output is both **human-readable** (explanations) and **machine-readable** (structured data) for further analysis! 🎉

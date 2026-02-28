# Complete Codebase Overview

## 🎯 Project Purpose

This is an **Explainable Cryptocurrency Trading System** that combines:
- **Causal Inference** (Double Machine Learning - DML)
- **Deep Learning** (LSTM models)
- **Large Language Model Integration** (Theia - Llama-3.1-8B fine-tuned for crypto)
- **Fuzzy Logic Gates** (Neuro-symbolic integration)
- **Portfolio Optimization** (Multiple strategies)

The system provides **both accurate predictions AND explanations** for every trading decision.

---

## 🏗️ System Architecture

### Core Flow: Theia → Logic Gates → DML → Predictions

```
1. Theia Model (LLM)
   ↓ Extracts causal knowledge
2. Logic Gates (Fuzzy Logic)
   ↓ Builds gate system from propositions
3. Constrained DML (Causal Inference)
   ↓ Estimates causal effects with constraints
4. Gate-Activated DML
   ↓ Modifies effects based on gate activations
5. Predictions
   ↓ Generates simple, explainable predictions
```

---

## 📦 Main Components

### 1. **Theia Integration** (`theia_integration.py`, `integrated_theia_system.py`)

**Purpose**: Integrates Theia (Chainbase-Labs/Theia-Llama-3.1-8B-v1) for crypto knowledge extraction

**What it does**:
- Loads Theia model from HuggingFace
- Probes causal relationships between events (e.g., "Fed Rate Hike") and metrics (e.g., "Exchange Netflow")
- Extracts logical propositions with:
  - Direction (positive/negative)
  - Monotonicity (does larger event → larger effect?)
  - Confidence scores
  - Natural language explanations

**Key Methods**:
- `probe_causal_relationship(event, metric)` - Asks Theia about a specific relationship
- `extract_knowledge_graph(events, metrics)` - Builds complete knowledge graph
- `batch_probe_relationships()` - Processes multiple relationships

---

### 2. **Logic Extraction** (`logic_extraction.py`)

**Purpose**: Converts Theia's natural language responses into structured logical propositions

**What it does**:
- Parses Theia's responses into `LogicalProposition` objects
- Each proposition contains:
  - Antecedent (event)
  - Consequent (metric)
  - Direction (↑ or ↓)
  - Confidence
  - Explanation

**Output**: List of propositions used to build logic gates

---

### 3. **Fuzzy Logic Gates** (`fuzzy_logic_gates.py`)

**Purpose**: Implements differentiable fuzzy logic gates for neuro-symbolic integration

**What it does**:
- **FuzzyAND**: Combines multiple conditions (product or min)
- **FuzzyOR**: Combines alternatives (probabilistic sum or max)
- **FuzzyImplication**: Implements "if-then" logic (if event is high, allow effect)
- **CausalGateLayer**: Layer of gates for each metric
- **FuzzyLogicGateSystem**: Complete gate system managing all relationships

**Key Concept**: Gates control how much an event affects a metric
- Gate activation = 1.0 → Full effect
- Gate activation = 0.0 → No effect
- Gate activation = 0.5 → Half effect

---

### 4. **Constrained DML** (`constrained_dml.py`)

**Purpose**: Estimates causal effects using Double Machine Learning with logic-based constraints

**What it does**:
- **Standard DML**: Uses machine learning to estimate causal effects while controlling for confounders
- **Constraints Applied**:
  - **Sign constraints**: Effect must have correct sign (positive/negative) from Theia
  - **Monotonicity**: Larger events must have larger effects (if monotonic)
- **Cross-validation**: Uses K-fold CV for robust estimates

**Key Methods**:
- `estimate_with_constraints()` - Estimates single causal effect
- `estimate_batch_with_constraints()` - Estimates multiple effects

**Output**: Causal effect (θ) with confidence intervals

---

### 5. **Gate-Activated DML** (`gate_activated_dml.py`)

**Purpose**: Modifies DML estimates based on logic gate activations

**What it does**:
1. Gets base DML estimate (from `ConstrainedDML`)
2. Calculates gate activation based on event magnitudes
3. Modifies effect: `modified_effect = base_effect × gate_activation`

**Example**:
- Base effect: -0.15 (Fed rate hike decreases exchange netflow)
- Gate activation: 0.87 (87% activation based on event magnitude)
- Modified effect: -0.15 × 0.87 = -0.1305

**Key Methods**:
- `estimate_with_gate_activations()` - Single relationship
- `estimate_batch_with_gates()` - Multiple relationships

---

### 6. **Factor Gate Mapping** (`factor_gate_mapping.py`)

**Purpose**: Maps events to factors/metrics they affect

**What it does**:
- Maintains mapping: Event → List of affected factors
- Maintains mapping: Factor → List of affecting events
- Used by gate system to determine which gates to activate

---

### 7. **Complete Flow Integration** (`run_complete_flow.py`)

**Purpose**: Orchestrates the entire flow from Theia to predictions

**What it does**:
1. Creates sample market data
2. Initializes Theia system
3. Extracts knowledge from Theia (events → metrics)
4. Builds logic gates from propositions
5. Prepares event inputs (e.g., Fed rate hike = 0.5 magnitude)
6. Runs DML with gate activations
7. Generates predictions with simple explanations

**Output Format**:
```
I predict the fed_rate_hike will affect exchange_netflow by decreasing it by 13.05%. 
I expect exchange_netflow to go DOWN accordingly.
```

---

### 8. **Data Collection** (`data_collector.py`, `free_onchain_data.py`)

**Purpose**: Collects market data from free APIs

**Data Sources** (100% FREE):
- **Prices**: Yahoo Finance (OHLCV data)
- **On-chain**: CoinMetrics API (exchange flows, MVRV, active addresses, etc.)
- **Network**: Blockchain.com (hash rate, difficulty)
- **Sentiment**: Alternative.me (Fear & Greed Index)
- **Macro**: FRED API (Fed rates, DXY, VIX, Treasury yields)

**Features Collected**:
- 8 On-chain metrics
- 22 Technical indicators
- 3 Sentiment scores
- 3 Macro factors
- **Total: 63 features**

---

### 9. **Trading System** (`trading_system.py`, `complete_trading_system.py`)

**Purpose**: Executes trading strategies based on predictions

**What it does**:
- Generates trading signals from predictions
- Manages positions (entry/exit)
- Risk management (stop-loss, take-profit)
- Portfolio allocation
- Performance tracking

**Key Features**:
- Multiple portfolio strategies (Risk Parity, Black-Litterman, etc.)
- Real-time trading execution
- Backtesting capabilities

---

### 10. **Portfolio Optimization** (`portfolio_optimization.py`)

**Purpose**: Optimizes portfolio allocations using various strategies

**Strategies Available**:
1. **Mean-Variance Optimization** (Markowitz)
2. **Risk Parity** (Equal risk contribution)
3. **Black-Litterman** (With causal-LSTM views)
4. **Hierarchical Risk Parity (HRP)**
5. **Minimum Variance**
6. **Maximum Sharpe Ratio**

**What it does**:
- Takes causal predictions as inputs
- Optimizes asset weights
- Considers risk constraints
- Generates allocation recommendations

---

### 11. **Backtesting** (`backtesting.py`, `comprehensive_multi_horizon_backtest.py`)

**Purpose**: Validates system performance on historical data

**What it does**:
- **Expanding Window Backtest**: Retrains model at each point (no look-ahead bias)
- Tests on multiple time horizons (1h, 4h, 1d, 1w)
- Calculates metrics:
  - Win rate
  - Sharpe ratio
  - Maximum drawdown
  - RMSE
  - Total return

**Key Results** (from documentation):
- **84% win rate** on weekly predictions
- **1.35 Sharpe ratio**
- **-23.5% max drawdown**

---

### 12. **Explainability Engine** (`explainability_engine.py`, `ai_explainer.py`)

**Purpose**: Generates human-readable explanations for predictions

**What it does**:
- Quantifies contribution of each factor (in dollars/percentages)
- Generates natural language summaries
- Creates visualizations
- Provides causal attribution

**Example Output**:
```
Market cap: +$2,400 (BULLISH)
Hash rate: +$5,500 (BULLISH)
Exchange outflow: -$1,200 (BEARISH)
Overall: BULLISH (+$6,700)
```

---

### 13. **Configuration** (`config.py`)

**Purpose**: Centralized configuration management

**Configurations**:
- **APIConfig**: API keys for data sources
- **CausalConfig**: Causal analysis parameters
- **LSTMConfig**: LSTM model parameters
- **TradingConfig**: Trading parameters (position sizes, stop-loss, etc.)
- **PortfolioConfig**: Portfolio optimization settings
- **TheiaConfig**: Theia model settings

---

## 🔄 Complete Workflow

### Training/Setup Phase:
1. **Data Collection**: Fetch historical data from free APIs
2. **Causal Discovery**: Run causal algorithms (PC, GES, LiNGAM) to find relationships
3. **Theia Knowledge Extraction**: Extract domain knowledge from Theia model
4. **Logic Gate Construction**: Build gates from Theia's propositions
5. **DML Training**: Train constrained DML models
6. **LSTM Training**: Train LSTM models on causal features

### Prediction Phase:
1. **Event Input**: User provides event magnitudes (e.g., Fed rate hike = 0.5)
2. **Theia Probes**: System asks Theia about relationships
3. **Gate Activation**: Gates activate based on event magnitudes
4. **DML Estimation**: Estimates causal effects with constraints
5. **Gate Modification**: Gates modify DML estimates
6. **Prediction Generation**: Creates simple predictions
7. **Portfolio Optimization**: Optimizes allocations
8. **Explanation**: Generates human-readable explanations

---

## 📊 Key Features

### 1. **Explainability**
- Every prediction has a quantified explanation
- Shows which factors contribute and by how much
- Natural language summaries for humans

### 2. **Causal Inference**
- Uses DML (not just correlation)
- Understands *why* things happen, not just *what* happens
- Constraints ensure logical consistency

### 3. **Neuro-Symbolic Integration**
- Combines neural networks (LSTM) with symbolic logic (gates)
- Theia provides domain knowledge
- Gates control neural network behavior

### 4. **Free Data Sources**
- No paid subscriptions required
- 100% reproducible research
- Uses CoinMetrics, Blockchain.com, Yahoo Finance

### 5. **Multiple Time Horizons**
- Short-term (1 hour)
- Medium-term (4 hours)
- Long-term (1 week+)
- Best performance on weekly predictions

### 6. **Multiple Portfolio Strategies**
- Adapts to different investor profiles
- Conservative, balanced, aggressive strategies
- Risk parity, Black-Litterman, etc.

---

## 🎯 Main Entry Points

### 1. **`run_complete_flow.py`**
- Complete flow: Theia → Gates → DML → Predictions
- Requires Theia model loaded

### 2. **`test_complete_flow.py`**
- Test version (works without Theia model)
- Uses mock propositions

### 3. **`run_live_predictions_flow.py`**
- Real-time predictions with live data

### 4. **`main.py`**
- Main trading system execution
- Crypto + stablecoin integration
- Portfolio optimization

### 5. **`backtesting.py`**
- Run backtests on historical data
- Validate system performance

---

## 📈 Performance Metrics

From backtesting results:
- **Win Rate**: 84.03% (weekly predictions)
- **Sharpe Ratio**: 1.35
- **Max Drawdown**: -23.5%
- **RMSE**: 3.46%

**Outperformance vs Baselines**:
- +30 percentage points vs Simple LSTM
- +26 percentage points vs Random Forest
- +22 percentage points vs Buy & Hold

---

## 🔧 Technical Stack

- **Python 3.8+**
- **PyTorch**: For LSTM models and fuzzy logic gates
- **Transformers**: For Theia model (HuggingFace)
- **scikit-learn**: For DML (Random Forest)
- **pandas/numpy**: Data manipulation
- **Free APIs**: CoinMetrics, Blockchain.com, Yahoo Finance, FRED

---

## 📚 Documentation Files

The codebase includes extensive documentation:
- **COMPLETE_FLOW_SUMMARY.md**: Flow explanation
- **THEIA_INTEGRATION_README.md**: Theia usage guide
- **EXECUTIVE_SUMMARY.md**: High-level overview
- **BACKTESTING_AND_PORTFOLIO_VALIDATION_ASSESSMENT.md**: Validation results
- **RESEARCH_PAPER_READINESS_ASSESSMENT.md**: Academic readiness
- And 100+ more documentation files

---

## 🎓 Research Contributions

1. **First causal-LSTM integration** for crypto trading
2. **Quantified explanations** for every prediction
3. **Neuro-symbolic integration** (Theia + Gates + DML)
4. **Free on-chain data integration** (democratizes access)
5. **Expanding window backtest** (eliminates look-ahead bias)

---

## 🚀 Usage Example

```python
# 1. Initialize Theia system
from integrated_theia_system import IntegratedTheiaSystem
theia = IntegratedTheiaSystem(load_theia=True)

# 2. Extract knowledge
events = ['fed_rate_hike', 'dxy_increase']
metrics = ['exchange_netflow', 'active_addresses']
knowledge = theia.extract_knowledge(events, metrics)

# 3. Build gates
from fuzzy_logic_gates import FuzzyLogicGateSystem
gates = FuzzyLogicGateSystem(theia.propositions)

# 4. Run DML with gates
from gate_activated_dml import GateActivatedDML
dml = GateActivatedDML()
event_inputs = {'fed_rate_hike': 0.5}
results = dml.estimate_batch_with_gates(df, events, metrics, features, event_inputs)

# 5. Generate predictions
predictions = generate_predictions(results)
```

---

## 📝 Summary

This codebase implements a **complete explainable cryptocurrency trading system** that:

1. **Extracts knowledge** from Theia (LLM) about causal relationships
2. **Builds logic gates** to control how events affect metrics
3. **Estimates causal effects** using constrained DML
4. **Modifies effects** based on gate activations
5. **Generates predictions** with simple explanations
6. **Optimizes portfolios** using multiple strategies
7. **Backtests** to validate performance
8. **Explains** every decision in human-readable format

The system is **research-ready** (with academic documentation) and **production-capable** (with real-time trading capabilities).

# Theia News/Event → On-Chain Metrics Integration

## Overview

The system now integrates Theia's explainable logic to connect **news/events** to **on-chain metrics**. Theia uses its trained knowledge to explain how market events affect on-chain behavior.

## How It Works

### 1. Event Detection
The system automatically detects events from market data:
- **Fed Rate Changes**: Detected from interest rate movements
- **DXY Movements**: Dollar strength/weakness
- **VIX Spikes**: Market volatility events
- **Fear & Greed**: Extreme market sentiment
- **Price Volatility**: High volatility periods
- **On-Chain Events**: Exchange flows, network activity changes

### 2. Theia Knowledge Extraction
For each detected event, Theia:
- Analyzes the causal relationship with on-chain metrics
- Explains **how** the event affects each metric
- Provides direction (increases/decreases)
- Gives confidence levels
- Explains the causal mechanism

### 3. On-Chain Metrics Analyzed
- `exchange_netflow`: Exchange inflows/outflows
- `active_addresses`: Network participation
- `hash_rate`: Mining activity
- `mvrvt_ratio`: Market value to realized value
- `sopr`: Spent output profit ratio

## Example Output

```
================================================================================
NEWS/EVENTS → ON-CHAIN METRICS EXPLANATION
================================================================================

EVENT: FED_RATE_HIKE (Magnitude: 0.75)
--------------------------------------------------------------------------------
Affects 3 on-chain metrics:
  • exchange_netflow: ↓ Fed rate hikes cause capital outflows from crypto exchanges
  • active_addresses: ↓ Higher rates reduce network participation
  • hash_rate: ↓ Mining becomes less profitable with higher rates

EVENT: DXY_INCREASE (Magnitude: 0.60)
--------------------------------------------------------------------------------
Affects 2 on-chain metrics:
  • exchange_netflow: ↓ Stronger dollar leads to crypto outflows
  • active_addresses: ↓ Dollar strength reduces crypto activity

DETAILED CAUSAL CHAINS:
--------------------------------------------------------------------------------
  fed_rate_hike → exchange_netflow ↓
    When the Federal Reserve raises interest rates, traditional assets become more 
    attractive relative to cryptocurrencies. This causes investors to move capital 
    from crypto exchanges to traditional markets, resulting in exchange outflows.
  
  fed_rate_hike → active_addresses ↓
    Higher interest rates reduce risk appetite and make crypto less attractive. 
    This leads to decreased network participation as fewer users transact on-chain.
  
  fed_rate_hike → hash_rate ↓
    Rising interest rates increase the cost of capital for miners. Combined with 
    potentially lower crypto prices, mining profitability decreases, causing some 
    miners to shut down operations.
```

## Integration Points

### 1. `theia_news_onchain_explainer.py`
- **`detect_events_from_data()`**: Detects events from market data
- **`explain_event_to_onchain()`**: Uses Theia to explain event → metric relationships
- **`generate_comprehensive_explanation()`**: Creates full explanation report

### 2. `live_prediction_with_explanations.py`
- Integrated `TheiaNewsOnchainExplainer` into live predictions
- Automatically detects events and generates explanations
- Includes explanations in prediction reports

## Causal Chain Structure

```
News/Event (e.g., Fed Rate Hike)
    ↓
Theia's Knowledge (Causal Mechanism)
    ↓
On-Chain Metric (e.g., exchange_netflow)
    ↓
Direction & Impact (↓ decreases)
    ↓
Price Impact (via prediction system)
```

## Usage

The integration is automatic when Theia is enabled:

```python
from live_prediction_with_explanations import LivePredictionWithExplanations

# Create system with Theia enabled
system = LivePredictionWithExplanations(
    symbols=['BTC', 'ETH', 'ADA'],
    timeframe_hours=24,
    use_theia=True  # Enables news → on-chain explanations
)

# Generate predictions (includes news → on-chain explanations)
results = system.generate_predictions_with_explanations()
```

## Output Structure

The explanations are included in:
1. **Prediction Reports**: Text reports with full explanations
2. **JSON Results**: Structured data with explanations
3. **Live Trading System**: Integrated into trading signals

## Key Features

1. **Automatic Event Detection**: No manual input needed
2. **Theia Knowledge**: Uses trained crypto knowledge
3. **Causal Chains**: Shows complete pathways
4. **Direction Indicators**: Clear ↑/↓ symbols
5. **Confidence Levels**: Shows how certain Theia is
6. **Natural Language**: Easy to understand explanations

## Example: Complete Flow

```
1. System detects: "fed_rate_hike" (magnitude: 0.75)
2. Theia analyzes: How does this affect on-chain metrics?
3. Theia explains:
   - exchange_netflow: ↓ (Fed rate hikes cause capital outflows)
   - active_addresses: ↓ (Higher rates reduce participation)
   - hash_rate: ↓ (Mining becomes less profitable)
4. System shows: Complete causal chains in report
5. Prediction uses: This knowledge to inform price predictions
```

## Benefits

1. **Understand Market Events**: See how news affects on-chain behavior
2. **Predictive Power**: On-chain metrics inform price predictions
3. **Explainable**: Clear causal chains from events to metrics
4. **Theia Knowledge**: Leverages trained crypto domain knowledge
5. **Automatic**: No manual event input required

The system now provides complete explanations of how news and events affect on-chain metrics, using Theia's trained knowledge! 🎉

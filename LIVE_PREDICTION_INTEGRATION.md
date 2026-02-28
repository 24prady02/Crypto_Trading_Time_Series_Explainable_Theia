# Live Prediction System Integration

## Overview

The simplified explainability engine has been integrated into the live prediction system. The system now:

1. **Uses last timeframe's data** to inform current predictions
2. **Provides simple, direct explanations** for each prediction
3. **Uses Theia's knowledge** (if enabled) for enhanced accuracy
4. **Generates predictions** with clear up/down expectations

## Key Features

### 1. Timeframe Analysis
- Analyzes the last N hours (default: 24 hours) to understand market conditions
- Extracts:
  - Price movements and trends
  - Volatility patterns
  - On-chain metric changes
  - Volume patterns

### 2. Simple Predictions
- Format: "I predict [event] will affect [factor] by [direction]ing it by [percentage]%"
- Clear direction: "I expect [factor] to go ↑/↓ accordingly"
- No complex activation logic - just direct predictions

### 3. Historical Context
- Uses last timeframe's performance to inform current predictions
- If last timeframe showed upward trend and prediction is up → trend continuation expected
- If last timeframe showed downward trend and prediction is down → trend continuation expected

## Usage

### Basic Usage

```python
from live_prediction_with_explanations import LivePredictionWithExplanations

# Create system
system = LivePredictionWithExplanations(
    symbols=['BTC', 'ETH', 'ADA'],
    timeframe_hours=24,  # Analyze last 24 hours
    use_theia=True  # Enable Theia for better explanations
)

# Generate predictions with explanations
results = system.generate_predictions_with_explanations()
```

### With Live Trading System

```python
from live_minute_trading import LiveMinuteTradingSystem

# Create system with explanations enabled
system = LiveMinuteTradingSystem(
    symbols=['BTC', 'ETH', 'ADA'],
    use_explanations=True  # Enable simple explanations
)

# Run analysis
results = system.run_analysis()
```

## Output Format

### Predictions

```
METRIC: BTC_PRICE
Predicted Value: 1250.5000
--------------------------------------------------------------------------------

I predict the fed_rate_hike will affect BTC_price by decreasing it by 13.05%. 
I expect BTC_price to go ↓ accordingly.

I predict the dxy_increase will affect BTC_price by decreasing it by 8.32%. 
I expect BTC_price to go ↓ accordingly.

Impact Breakdown:
  • fed_rate_hike: ↓ decreases by 13.05%
  • dxy_increase: ↓ decreases by 8.32%
  • vix_spike: ↑ increases by 5.21%
```

### Timeframe Analysis

```
LAST TIMEFRAME ANALYSIS:
--------------------------------------------------------------------------------
Period: 2024-01-14T10:00:00 to 2024-01-15T10:00:00
Price Change: +5.23%
Trend: UP
Volatility: 2.45%

Based on the last 24h showing a +5.23% increase, 
the upward trend is expected to continue.
```

## How It Works

### 1. Data Collection
- Fetches real-time market data
- Collects on-chain metrics
- Gathers technical indicators

### 2. Timeframe Analysis
- Analyzes last N hours of data
- Calculates price movements, trends, volatility
- Tracks on-chain metric changes

### 3. Event Extraction
- Extracts event magnitudes from current data:
  - Fear & Greed Index
  - DXY (Dollar Index)
  - VIX (Volatility Index)
  - Price volatility
  - On-chain metric changes

### 4. Prediction Generation
- Uses causal analysis to generate predictions
- Applies Theia knowledge (if enabled)
- Generates simple explanations

### 5. Explanation Generation
- Creates direct predictions: "I predict X will affect Y by Z%"
- Adds direction: "I expect Y to go ↑/↓ accordingly"
- Includes timeframe context if relevant

## Integration Points

### 1. `live_prediction_with_explanations.py`
- Main module for live predictions with explanations
- Integrates with `RealTimeCausalPredictor`
- Uses `ExplainabilityEngine` for simple explanations
- Analyzes last timeframe to inform predictions

### 2. `live_minute_trading.py`
- Updated to optionally use explanation system
- Can use simple explanations or fallback to hedge fund style
- Maintains backward compatibility

### 3. `explainability_engine.py`
- Simplified to generate direct predictions
- Format: "I predict X will affect Y by Z%"
- Clear direction indicators (↑/↓)

## Benefits

1. **Better Accuracy**: Uses last timeframe's data to inform predictions
2. **Clear Explanations**: Simple, direct predictions anyone can understand
3. **Historical Context**: Understands market trends and patterns
4. **Theia Integration**: Uses Theia's knowledge for enhanced accuracy (optional)

## Example Output

```
================================================================================
LIVE PREDICTIONS WITH EXPLANATIONS
================================================================================

SYMBOL: BTC
================================================================================

LAST TIMEFRAME ANALYSIS:
--------------------------------------------------------------------------------
Period: 2024-01-14T10:00:00 to 2024-01-15T10:00:00
Price Change: +5.23%
Trend: UP
Volatility: 2.45%

1H PREDICTION:
--------------------------------------------------------------------------------
Current Price: $42,500.00
Predicted Price: $42,650.00
Expected Return: +0.35%
Confidence: 75.00%

PREDICTIONS:
--------------------------------------------------------------------------------
I predict the price will increase by 0.35%. 
I expect the price to go ↑ accordingly.

Based on the last 24h showing a +5.23% increase, 
the upward trend is expected to continue.
```

## Configuration

### Timeframe Hours
- Default: 24 hours
- Can be adjusted based on trading strategy
- Longer timeframes = more historical context
- Shorter timeframes = more recent market conditions

### Theia Integration
- Optional: `use_theia=True` enables Theia knowledge
- Provides enhanced explanations with policy context
- Falls back to simple explanations if Theia unavailable

## Files

- `live_prediction_with_explanations.py`: Main integration module
- `live_minute_trading.py`: Updated to use explanations
- `explainability_engine.py`: Simplified explanation engine
- `LIVE_PREDICTION_INTEGRATION.md`: This documentation

## Next Steps

1. Run the system to see predictions with explanations
2. Adjust `timeframe_hours` based on your strategy
3. Enable/disable Theia based on your needs
4. Review output files in `output/` directory

The system is now ready to provide accurate predictions with clear, simple explanations! 🎉

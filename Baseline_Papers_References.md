# Complete References for Baseline Comparison Papers

## 1. Simple LSTM (McNally et al., 2018)

**Full Citation:**
McNally, S., Roche, J., & Caton, S. (2018). Predicting the price of Bitcoin using machine learning. In *2018 26th Euromicro International Conference on Parallel, Distributed and Network-based Processing (PDP)* (pp. 339-343). IEEE. https://doi.org/10.1109/PDP2018.2018.00060

**Original Implementation Details:**
- **Architecture:** Standard LSTM architecture: 2 layers with 50 units each, dropout rate of 0.2, Mean Squared Error (MSE) loss function, Adam optimizer with learning rate 0.001
- **Original Application:** Cryptocurrency (Bitcoin) price prediction
- **Original Prediction Horizon:** Daily predictions
- **Original Dataset:** Bitcoin price data
- **Original Performance:** Reported directional accuracy for daily Bitcoin price predictions

**Adaptation for Weekly Predictions (Our Implementation):**
- The model was adapted for weekly predictions by training on historical data up to each prediction point and forecasting 7 days ahead
- Input sequence length was set to 30 days to capture monthly patterns relevant for weekly predictions
- Training Protocol: Trained using expanding-window methodology with 90-day initial training window, expanding by 7 days (1 week) at each iteration
- Early stopping with patience of 15 epochs was implemented to prevent overfitting
- Feature Set: Used the same 63 features as our system but without causal filtering, maintaining the correlation-based approach described in the original paper

---

## 2. Random Forest (Sebastiao & Godinho, 2021)

**Full Citation:**
Sebastiao, H., & Godinho, P. (2021). Predicting and trading cryptocurrency with machine learning techniques. *International Journal of Forecasting*, 37(1), 499-516. https://doi.org/10.1016/j.ijforecast.2020.06.005

**Original Implementation Details:**
- **Architecture:** Random Forest with hyperparameters: 100 trees, max depth=10, min samples split=5, min samples leaf=2, bootstrap=True
- **Original Application:** Cryptocurrency price prediction and trading
- **Original Prediction Horizon:** Daily predictions
- **Original Dataset:** Multiple cryptocurrencies (Bitcoin, Ethereum, and others)
- **Original Performance:** Reported accuracy metrics for daily cryptocurrency price predictions

**Adaptation for Weekly Predictions (Our Implementation):**
- Adapted for weekly predictions using rolling window regression approach
- At each prediction point, the model is trained on all available historical data and makes a 7-day ahead prediction
- Feature Engineering: Used the same feature engineering pipeline as our system including technical indicators, on-chain metrics, and sentiment data
- Training Protocol: Expanding-window training with retraining at each prediction point to adapt to changing market conditions

---

## 3. CNN-LSTM Ensemble (Livieris et al., 2020)

**Full Citation:**
Livieris, I. E., Pintelas, E., & Pintelas, P. (2020). A CNN-LSTM model for gold price time-series forecasting. *Neural Computing and Applications*, 32(23), 17351-17360. https://doi.org/10.1007/s00521-020-04867-x

**Original Implementation Details:**
- **Architecture:** CNN-LSTM hybrid architecture consisting of 1D convolutional layers (64 filters, kernel size 3) followed by max pooling, feeding into LSTM layers (100 units) and dense output layer
- **Original Application:** Gold price forecasting (commodity market)
- **Original Prediction Horizon:** Daily/Short-term predictions for gold prices
- **Original Dataset:** Gold price time-series data
- **Original Performance:** Reported forecasting accuracy for gold price predictions

**Adaptation for Cryptocurrency Weekly Predictions (Our Implementation):**
- The architecture was adapted for cryptocurrency data by adjusting input dimensions to match our 63 features and retraining from scratch on cryptocurrency data
- Training Details: Trained with MSE loss, Adam optimizer (learning rate 0.001), batch size 32, for 100 epochs with early stopping
- Ensemble Approach: Used bagging ensemble of 10 CNN-LSTM models with different random initializations, with final prediction as average of ensemble predictions

---

## 4. LSTM (Fischer & Krauss, 2018)

**Full Citation:**
Fischer, T., & Krauss, C. (2018). Deep learning with long short-term memory networks for financial market predictions. *European Journal of Operational Research*, 270(2), 654-669. https://doi.org/10.1016/j.ejor.2017.11.054

**Original Implementation Details:**
- **Architecture:** LSTM methodology: 2 LSTM layers with 100 and 50 units respectively, dropout rate of 0.2, dense output layer with linear activation
- **Original Application:** S&P 500 stock market data (equity markets)
- **Original Prediction Horizon:** Daily predictions for stock market returns
- **Original Dataset:** S&P 500 constituent stocks
- **Original Performance:** Reported directional accuracy and return predictions for stock market data (not cryptocurrency-specific)

**Adaptation for Cryptocurrency Data (Our Implementation):**
- The methodology was implemented from their paper description and adapted for cryptocurrency weekly predictions
- Input sequence length was set to 21 days (3 weeks) to capture patterns at weekly scale
- Training Protocol: Trained with Adam optimizer (learning rate 0.001), batch size 64, for 200 epochs with early stopping based on validation loss
- Feature Processing: Used standardized features (zero mean, unit variance) as described in their original paper

---

## Summary of Baseline Characteristics

| Baseline | Original Domain | Original Horizon | Cryptocurrency-Specific | Weekly Predictions Reported |
|----------|----------------|------------------|------------------------|---------------------------|
| McNally et al. (2018) | Cryptocurrency (Bitcoin) | Daily | Yes | No (adapted by us) |
| Sebastiao & Godinho (2021) | Cryptocurrency | Daily | Yes | No (adapted by us) |
| Livieris et al. (2020) | Gold (Commodity) | Daily | No (adapted by us) | No (adapted by us) |
| Fischer & Krauss (2018) | S&P 500 (Stocks) | Daily | No (adapted by us) | No (adapted by us) |

---

## Notes on Implementation

All baseline models were implemented using the expanding-window backtesting methodology to ensure fair comparison:
- **Training Window:** Starts with minimum 180 days of training data
- **Expansion:** Window expands by the prediction horizon (1 day for daily, 7 days for weekly) at each iteration
- **No Look-ahead Bias:** Models only use data available up to the prediction point
- **Feature Consistency:** All models use the same 63-feature set for fair comparison, with baseline models using correlation-based feature selection while our system uses causal filtering

---

## Additional Context

- **McNally et al. (2018)** and **Sebastiao & Godinho (2021)** are the only two baselines that originally reported cryptocurrency-specific results for daily predictions
- **Livieris et al. (2020)** and **Fischer & Krauss (2018)** were originally developed for other financial markets (gold and stocks, respectively) and were adapted to cryptocurrency data for this comparison
- None of the baseline papers reported weekly prediction results for cryptocurrency; all weekly predictions were generated by adapting the original methodologies to weekly horizons using our expanding-window backtesting framework

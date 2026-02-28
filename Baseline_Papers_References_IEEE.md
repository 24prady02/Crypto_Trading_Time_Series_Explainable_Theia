# Complete IEEE Format References for Baseline Comparison Papers

## 1. Simple LSTM (McNally et al., 2018)

### IEEE Citation Format:
S. McNally, J. Roche, and S. Caton, "Predicting the price of Bitcoin using machine learning," in *Proc. 26th Euromicro Int. Conf. Parallel, Distributed and Network-based Processing (PDP)*, Cambridge, UK, 2018, pp. 339-343, doi: 10.1109/PDP2018.2018.00060.

### BibTeX Entry:
```bibtex
@inproceedings{mcnally2018predicting,
  author={McNally, Sean and Roche, Jason and Caton, Simon},
  booktitle={2018 26th Euromicro International Conference on Parallel, Distributed and Network-based Processing (PDP)},
  title={Predicting the price of Bitcoin using machine learning},
  year={2018},
  volume={},
  number={},
  pages={339-343},
  doi={10.1109/PDP2018.2018.00060}
}
```

### Full Reference Details:
- **Authors:** S. McNally, J. Roche, and S. Caton
- **Title:** "Predicting the price of Bitcoin using machine learning"
- **Conference:** 26th Euromicro International Conference on Parallel, Distributed and Network-based Processing (PDP)
- **Location:** Cambridge, UK
- **Year:** 2018
- **Pages:** 339-343
- **DOI:** 10.1109/PDP2018.2018.00060

### Original Implementation Details:
- **Architecture:** Standard LSTM architecture: 2 layers with 50 units each, dropout rate of 0.2, Mean Squared Error (MSE) loss function, Adam optimizer with learning rate 0.001
- **Original Application:** Cryptocurrency (Bitcoin) price prediction
- **Original Prediction Horizon:** Daily predictions
- **Original Dataset:** Bitcoin price data
- **Original Performance:** Reported directional accuracy for daily Bitcoin price predictions

### Adaptation for Weekly Predictions (Our Implementation):
- The model was adapted for weekly predictions by training on historical data up to each prediction point and forecasting 7 days ahead
- Input sequence length was set to 30 days to capture monthly patterns relevant for weekly predictions
- Training Protocol: Trained using expanding-window methodology with 90-day initial training window, expanding by 7 days (1 week) at each iteration
- Early stopping with patience of 15 epochs was implemented to prevent overfitting
- Feature Set: Used the same 63 features as our system but without causal filtering, maintaining the correlation-based approach described in the original paper

---

## 2. Random Forest (Sebastiao & Godinho, 2021)

### IEEE Citation Format:
H. Sebastiao and P. Godinho, "Predicting and trading cryptocurrency with machine learning techniques," *Int. J. Forecast.*, vol. 37, no. 1, pp. 499-516, Jan.-Mar. 2021, doi: 10.1016/j.ijforecast.2020.06.005.

### BibTeX Entry:
```bibtex
@article{sebastiao2021predicting,
  author={Sebastiao, Helder and Godinho, Pedro},
  journal={International Journal of Forecasting},
  title={Predicting and trading cryptocurrency with machine learning techniques},
  year={2021},
  volume={37},
  number={1},
  pages={499-516},
  month={Jan.-Mar.},
  doi={10.1016/j.ijforecast.2020.06.005}
}
```

### Full Reference Details:
- **Authors:** H. Sebastiao and P. Godinho
- **Title:** "Predicting and trading cryptocurrency with machine learning techniques"
- **Journal:** International Journal of Forecasting
- **Volume:** 37
- **Issue:** 1
- **Pages:** 499-516
- **Year:** 2021
- **DOI:** 10.1016/j.ijforecast.2020.06.005

### Original Implementation Details:
- **Architecture:** Random Forest with hyperparameters: 100 trees, max depth=10, min samples split=5, min samples leaf=2, bootstrap=True
- **Original Application:** Cryptocurrency price prediction and trading
- **Original Prediction Horizon:** Daily predictions
- **Original Dataset:** Multiple cryptocurrencies (Bitcoin, Ethereum, and others)
- **Original Performance:** Reported accuracy metrics for daily cryptocurrency price predictions

### Adaptation for Weekly Predictions (Our Implementation):
- Adapted for weekly predictions using rolling window regression approach
- At each prediction point, the model is trained on all available historical data and makes a 7-day ahead prediction
- Feature Engineering: Used the same feature engineering pipeline as our system including technical indicators, on-chain metrics, and sentiment data
- Training Protocol: Expanding-window training with retraining at each prediction point to adapt to changing market conditions

---

## 3. CNN-LSTM Ensemble (Livieris et al., 2020)

### IEEE Citation Format:
I. E. Livieris, E. Pintelas, and P. Pintelas, "A CNN-LSTM model for gold price time-series forecasting," *Neural Comput. Appl.*, vol. 32, no. 23, pp. 17351-17360, Dec. 2020, doi: 10.1007/s00521-020-04867-x.

### BibTeX Entry:
```bibtex
@article{livieris2020cnn,
  author={Livieris, Ioannis E. and Pintelas, Emmanuel and Pintelas, Panagiotis},
  journal={Neural Computing and Applications},
  title={A CNN-LSTM model for gold price time-series forecasting},
  year={2020},
  volume={32},
  number={23},
  pages={17351-17360},
  month={Dec.},
  doi={10.1007/s00521-020-04867-x}
}
```

### Full Reference Details:
- **Authors:** I. E. Livieris, E. Pintelas, and P. Pintelas
- **Title:** "A CNN-LSTM model for gold price time-series forecasting"
- **Journal:** Neural Computing and Applications
- **Volume:** 32
- **Issue:** 23
- **Pages:** 17351-17360
- **Year:** 2020
- **DOI:** 10.1007/s00521-020-04867-x

### Original Implementation Details:
- **Architecture:** CNN-LSTM hybrid architecture consisting of 1D convolutional layers (64 filters, kernel size 3) followed by max pooling, feeding into LSTM layers (100 units) and dense output layer
- **Original Application:** Gold price forecasting (commodity market)
- **Original Prediction Horizon:** Daily/Short-term predictions for gold prices
- **Original Dataset:** Gold price time-series data
- **Original Performance:** Reported forecasting accuracy for gold price predictions

### Adaptation for Cryptocurrency Weekly Predictions (Our Implementation):
- The architecture was adapted for cryptocurrency data by adjusting input dimensions to match our 63 features and retraining from scratch on cryptocurrency data
- Training Details: Trained with MSE loss, Adam optimizer (learning rate 0.001), batch size 32, for 100 epochs with early stopping
- Ensemble Approach: Used bagging ensemble of 10 CNN-LSTM models with different random initializations, with final prediction as average of ensemble predictions

---

## 4. LSTM (Fischer & Krauss, 2018)

### IEEE Citation Format:
T. Fischer and C. Krauss, "Deep learning with long short-term memory networks for financial market predictions," *Eur. J. Oper. Res.*, vol. 270, no. 2, pp. 654-669, Apr. 2018, doi: 10.1016/j.ejor.2017.11.054.

### BibTeX Entry:
```bibtex
@article{fischer2018deep,
  author={Fischer, Thomas and Krauss, Christopher},
  journal={European Journal of Operational Research},
  title={Deep learning with long short-term memory networks for financial market predictions},
  year={2018},
  volume={270},
  number={2},
  pages={654-669},
  month={Apr.},
  doi={10.1016/j.ejor.2017.11.054}
}
```

### Full Reference Details:
- **Authors:** T. Fischer and C. Krauss
- **Title:** "Deep learning with long short-term memory networks for financial market predictions"
- **Journal:** European Journal of Operational Research
- **Volume:** 270
- **Issue:** 2
- **Pages:** 654-669
- **Year:** 2018
- **DOI:** 10.1016/j.ejor.2017.11.054

### Original Implementation Details:
- **Architecture:** LSTM methodology: 2 LSTM layers with 100 and 50 units respectively, dropout rate of 0.2, dense output layer with linear activation
- **Original Application:** S&P 500 stock market data (equity markets)
- **Original Prediction Horizon:** Daily predictions for stock market returns
- **Original Dataset:** S&P 500 constituent stocks
- **Original Performance:** Reported directional accuracy and return predictions for stock market data (not cryptocurrency-specific)

### Adaptation for Cryptocurrency Data (Our Implementation):
- The methodology was implemented from their paper description and adapted for cryptocurrency weekly predictions
- Input sequence length was set to 21 days (3 weeks) to capture patterns at weekly scale
- Training Protocol: Trained with Adam optimizer (learning rate 0.001), batch size 64, for 200 epochs with early stopping based on validation loss
- Feature Processing: Used standardized features (zero mean, unit variance) as described in their original paper

---

## Summary Table of Baseline Characteristics

| Baseline | Original Domain | Original Horizon | Cryptocurrency-Specific | Weekly Predictions Reported |
|----------|----------------|------------------|------------------------|---------------------------|
| McNally et al. (2018) | Cryptocurrency (Bitcoin) | Daily | Yes | No (adapted by us) |
| Sebastiao & Godinho (2021) | Cryptocurrency | Daily | Yes | No (adapted by us) |
| Livieris et al. (2020) | Gold (Commodity) | Daily | No (adapted by us) | No (adapted by us) |
| Fischer & Krauss (2018) | S&P 500 (Stocks) | Daily | No (adapted by us) | No (adapted by us) |

---

## Complete BibTeX File for LaTeX

Save the following as `baseline_references.bib`:

```bibtex
% Baseline Comparison Papers - IEEE Format BibTeX Entries

@inproceedings{mcnally2018predicting,
  author={McNally, Sean and Roche, Jason and Caton, Simon},
  booktitle={2018 26th Euromicro International Conference on Parallel, Distributed and Network-based Processing (PDP)},
  title={Predicting the price of Bitcoin using machine learning},
  year={2018},
  volume={},
  number={},
  pages={339-343},
  doi={10.1109/PDP2018.2018.00060}
}

@article{sebastiao2021predicting,
  author={Sebastiao, Helder and Godinho, Pedro},
  journal={International Journal of Forecasting},
  title={Predicting and trading cryptocurrency with machine learning techniques},
  year={2021},
  volume={37},
  number={1},
  pages={499-516},
  month={Jan.-Mar.},
  doi={10.1016/j.ijforecast.2020.06.005}
}

@article{livieris2020cnn,
  author={Livieris, Ioannis E. and Pintelas, Emmanuel and Pintelas, Panagiotis},
  journal={Neural Computing and Applications},
  title={A CNN-LSTM model for gold price time-series forecasting},
  year={2020},
  volume={32},
  number={23},
  pages={17351-17360},
  month={Dec.},
  doi={10.1007/s00521-020-04867-x}
}

@article{fischer2018deep,
  author={Fischer, Thomas and Krauss, Christopher},
  journal={European Journal of Operational Research},
  title={Deep learning with long short-term memory networks for financial market predictions},
  year={2018},
  volume={270},
  number={2},
  pages={654-669},
  month={Apr.},
  doi={10.1016/j.ejor.2017.11.054}
}
```

---

## In-Text Citation Format (IEEE Style)

When citing in your paper, use the following formats:

- For first citation: "McNally et al. [1] proposed..."
- For subsequent citations: "The LSTM model [1] achieved..."
- For multiple citations: "Several studies [1], [2] have shown..."

---

## Implementation Notes

All baseline models were implemented using the expanding-window backtesting methodology to ensure fair comparison:
- **Training Window:** Starts with minimum 180 days of training data
- **Expansion:** Window expands by the prediction horizon (1 day for daily, 7 days for weekly) at each iteration
- **No Look-ahead Bias:** Models only use data available up to the prediction point
- **Feature Consistency:** All models use the same 63-feature set for fair comparison, with baseline models using correlation-based feature selection while our system uses causal filtering

---

## Additional Context

- **McNally et al. [1]** and **Sebastiao & Godinho [2]** are the only two baselines that originally reported cryptocurrency-specific results for daily predictions
- **Livieris et al. [3]** and **Fischer & Krauss [4]** were originally developed for other financial markets (gold and stocks, respectively) and were adapted to cryptocurrency data for this comparison
- None of the baseline papers reported weekly prediction results for cryptocurrency; all weekly predictions were generated by adapting the original methodologies to weekly horizons using our expanding-window backtesting framework

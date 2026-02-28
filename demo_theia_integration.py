"""
Demo script for Theia D²ORA Integration
Demonstrates the complete integrated system workflow
"""

import logging
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

from integrated_theia_system import IntegratedTheiaSystem

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def create_demo_data():
    """Create demo data for testing"""
    # Generate synthetic time series data
    n_samples = 1000
    n_features = 20
    seq_len = 60
    
    # Create dates
    dates = pd.date_range(start='2023-01-01', periods=n_samples, freq='D')
    
    # Create DataFrame with features
    np.random.seed(42)
    data = {}
    
    # Price data
    price = 50000 + np.cumsum(np.random.randn(n_samples) * 1000)
    data['price'] = price
    
    # Returns
    data['next_1d_return'] = np.diff(price, prepend=price[0]) / price
    data['next_5d_return'] = (price[5:] - price[:-5]) / price[:-5]
    data['next_21d_return'] = (price[21:] - price[:-21]) / price[:-21]
    
    # On-chain metrics
    data['exchange_netflow'] = np.random.randn(n_samples) * 1000
    data['active_addresses'] = 1000000 + np.random.randn(n_samples) * 50000
    data['hash_rate'] = 200000 + np.random.randn(n_samples) * 10000
    data['mvrvt_ratio'] = 1.5 + np.random.randn(n_samples) * 0.3
    data['sopr'] = 1.0 + np.random.randn(n_samples) * 0.1
    
    # Event variables
    data['fed_rate_hike'] = np.random.choice([0, 0.25, 0.5], n_samples)
    data['bitcoin_halving'] = (dates.day == 1).astype(float) * 0.5
    data['regulatory_news'] = np.random.choice([0, 1], n_samples, p=[0.9, 0.1])
    
    # Technical indicators
    for i in range(10):
        data[f'feature_{i}'] = np.random.randn(n_samples)
    
    df = pd.DataFrame(data, index=dates)
    
    # Create sequences for LSTM
    X = []
    y = []
    
    for i in range(seq_len, len(df)):
        X.append(df.iloc[i-seq_len:i][[f'feature_{j}' for j in range(10)] + 
                                      ['exchange_netflow', 'active_addresses', 'hash_rate', 
                                       'mvrvt_ratio', 'sopr', 'fed_rate_hike', 
                                       'bitcoin_halving', 'regulatory_news']].values)
        y.append(df.iloc[i][['next_1d_return', 'next_5d_return']].values)
    
    X = np.array(X)
    y = np.array(y)
    
    # Split train/test
    split_idx = int(len(X) * 0.8)
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    
    return df, X_train, y_train, X_test, y_test

def main():
    """Main demo function"""
    logger.info("=" * 80)
    logger.info("THEIA D²ORA INTEGRATION DEMO")
    logger.info("=" * 80)
    
    # Create demo data
    logger.info("Creating demo data...")
    df, X_train, y_train, X_test, y_test = create_demo_data()
    logger.info(f"✅ Created data: {len(df)} samples, {X_train.shape[0]} training sequences")
    
    # Define events and metrics
    events = ['fed_rate_hike', 'bitcoin_halving', 'regulatory_news']
    metrics = ['exchange_netflow', 'active_addresses', 'next_1d_return', 'next_5d_return']
    features = [f'feature_{i}' for i in range(10)] + ['mvrvt_ratio', 'sopr']
    
    # Initialize system (set load_theia=False for testing without model)
    logger.info("\nInitializing integrated system...")
    system = IntegratedTheiaSystem(
        theia_model_name="Chainbase-Labs/Theia-Llama-3.1-8B-v1",
        device="cpu",  # Use "cuda" if GPU available
        load_theia=False  # Set to True to load actual Theia model
    )
    
    # Run complete pipeline
    logger.info("\nRunning complete pipeline...")
    event_inputs = {
        'fed_rate_hike': 0.5,
        'bitcoin_halving': 0.0,
        'regulatory_news': 1.0
    }
    
    try:
        results = system.run_complete_pipeline(
            df=df,
            events=events,
            metrics=metrics,
            features=features,
            X_train=X_train,
            y_train=y_train,
            X_test=X_test[:1],  # Just one test sample for demo
            event_inputs=event_inputs,
            context="Cryptocurrency market analysis"
        )
        
        # Display results
        logger.info("\n" + "=" * 80)
        logger.info("RESULTS")
        logger.info("=" * 80)
        
        logger.info("\n📊 Knowledge Graph Summary:")
        logger.info(results['knowledge_graph'].get('summary', 'N/A'))
        
        logger.info("\n📈 DML Results (sample):")
        for (event, metric), result in list(results['dml_results'].items())[:5]:
            logger.info(f"  {event} → {metric}: effect = {result.get('effect', 0):.4f}")
        
        logger.info("\n🔮 Predictions:")
        logger.info(f"  Predictions shape: {results['predictions'].shape}")
        logger.info(f"  Sample prediction: {results['predictions'][0]}")
        
        logger.info("\n📝 Full Explanation Report:")
        logger.info(results['full_report'])
        
        logger.info("\n✅ Demo completed successfully!")
        
    except Exception as e:
        logger.error(f"❌ Error running pipeline: {e}", exc_info=True)

if __name__ == "__main__":
    main()

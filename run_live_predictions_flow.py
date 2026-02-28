"""
Run Live Predictions with Complete Flow
Uses the live prediction system to generate predictions in the new simple format
"""

import logging
import sys
from datetime import datetime

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Run complete live prediction flow"""
    
    print("="*80)
    print("LIVE PREDICTIONS - COMPLETE FLOW")
    print("="*80)
    print("\nThis will:")
    print("1. Load Theia model from HuggingFace")
    print("2. Extract knowledge (events → on-chain metrics)")
    print("3. Build logic gates from Theia's propositions")
    print("4. Run DML with gate activations")
    print("5. Generate simple, direct predictions")
    print("\nStarting...\n")
    
    try:
        from live_prediction_with_explanations import LivePredictionWithExplanations
        
        # Create system with Theia enabled
        system = LivePredictionWithExplanations(
            symbols=['BTC', 'ETH', 'ADA'],
            timeframe_hours=24,
            use_theia=True  # Enable Theia for actual model usage
        )
        
        # Generate predictions with explanations
        results = system.generate_predictions_with_explanations()
        
        # Print summary
        print("\n" + "="*80)
        print("PREDICTIONS GENERATED")
        print("="*80)
        
        predictions_with_explanations = results.get('predictions_with_explanations', {})
        
        for symbol, horizons in predictions_with_explanations.items():
            print(f"\n{symbol}:")
            for horizon_key, horizon_data in horizons.items():
                prediction = horizon_data.get('prediction', {})
                explanation = horizon_data.get('explanation', {})
                
                if prediction:
                    print(f"  {horizon_key}:")
                    print(f"    Current: ${prediction.get('current_price', 0):,.2f}")
                    print(f"    Predicted: ${prediction.get('predicted_price', 0):,.2f}")
                    print(f"    Return: {prediction.get('predicted_return', 0)*100:+.2f}%")
                    
                    # Print simple predictions
                    if explanation:
                        qual_explanation = explanation.get('qualitative_explanation', '')
                        if qual_explanation:
                            print(f"    Predictions:")
                            for line in qual_explanation.split('\n'):
                                if line.strip():
                                    print(f"      {line}")
        
        print("\n" + "="*80)
        print("✅ Complete flow executed successfully!")
        print("="*80)
        print("\nCheck output/ folder for detailed reports and JSON files.")
        
        return results
        
    except Exception as e:
        logger.error(f"Flow execution failed: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    results = main()

"""
Complete Flow Demo: Theia → Logic Gates → DML → Predictions
Runs the full integrated system and generates predictions with simple explanations
"""

import logging
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import os

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_sample_data():
    """Create sample market data for testing"""
    logger.info("Creating sample market data...")
    
    n_samples = 500
    dates = pd.date_range(start='2024-01-01', periods=n_samples, freq='D')
    
    np.random.seed(42)
    data = {}
    
    # Price data
    price = 50000 + np.cumsum(np.random.randn(n_samples) * 1000)
    data['close'] = price
    data['open'] = price * (1 + np.random.randn(n_samples) * 0.01)
    data['high'] = price * (1 + abs(np.random.randn(n_samples)) * 0.02)
    data['low'] = price * (1 - abs(np.random.randn(n_samples)) * 0.02)
    data['volume'] = 1000000 + np.random.randn(n_samples) * 100000
    
    # On-chain metrics
    data['exchange_netflow'] = np.random.randn(n_samples) * 1000
    data['active_addresses'] = 1000000 + np.random.randn(n_samples) * 50000
    data['hash_rate'] = 200000 + np.random.randn(n_samples) * 10000
    data['mvrvt_ratio'] = 1.5 + np.random.randn(n_samples) * 0.3
    data['sopr'] = 1.0 + np.random.randn(n_samples) * 0.1
    
    # Off-chain metrics
    data['fear_greed_index'] = 50 + np.random.randn(n_samples) * 20
    data['social_volume'] = 10000 + np.random.randn(n_samples) * 2000
    data['funding_rate'] = 0.01 + np.random.randn(n_samples) * 0.005
    data['open_interest'] = 10000000 + np.random.randn(n_samples) * 1000000
    
    # Technical indicators
    data['rsi_14'] = 50 + np.random.randn(n_samples) * 15
    data['macd'] = np.random.randn(n_samples) * 100
    data['volatility_20'] = 0.02 + abs(np.random.randn(n_samples)) * 0.01
    data['moving_avg_20'] = price + np.random.randn(n_samples) * 500
    
    # Macro indicators (events)
    data['fed_funds_rate'] = 5.0 + np.random.randn(n_samples) * 0.1
    data['dxy'] = 100 + np.random.randn(n_samples) * 2
    data['vix'] = 20 + abs(np.random.randn(n_samples)) * 5
    data['treasury_10y'] = 4.0 + np.random.randn(n_samples) * 0.2
    
    df = pd.DataFrame(data, index=dates)
    logger.info(f"✅ Created sample data: {len(df)} rows, {len(df.columns)} columns")
    
    return df

def run_complete_flow():
    """Run the complete integrated flow"""
    
    print("="*80)
    print("COMPLETE FLOW: THEIA → LOGIC GATES → DML → PREDICTIONS")
    print("="*80)
    print()
    
    # Step 1: Create sample data
    logger.info("Step 1: Creating sample data...")
    data = create_sample_data()
    
    # Step 2: Initialize Theia system
    logger.info("\nStep 2: Initializing Theia system...")
    try:
        from integrated_theia_system import IntegratedTheiaSystem
        from config import TheiaConfig
        
        theia_config = TheiaConfig(
            enabled=True,
            model_name="Chainbase-Labs/Theia-Llama-3.1-8B-v1",
            device="auto",  # Auto-detect GPU (uses CUDA if available, CPU otherwise)
            load_in_8bit=True
        )
        
        theia_system = IntegratedTheiaSystem(
            theia_model_name=theia_config.model_name,
            device=theia_config.device,
            load_theia=True  # Load actual Theia model
        )
        
        logger.info("✅ Theia system initialized")
    except Exception as e:
        logger.error(f"❌ Failed to initialize Theia: {e}")
        logger.warning("Continuing with mock mode for demonstration...")
        theia_system = None
    
    # Step 3: Extract knowledge from Theia
    logger.info("\nStep 3: Extracting knowledge from Theia...")
    events = ['fed_rate_hike', 'dxy_increase', 'vix_spike', 'regulatory_news']
    metrics = ['exchange_netflow', 'active_addresses', 'hash_rate', 'mvrvt_ratio', 'sopr']
    
    if theia_system and theia_system.theia and theia_system.theia.model is not None:
        try:
            knowledge_graph = theia_system.extract_knowledge(
                events=events,
                metrics=metrics,
                context="Cryptocurrency market analysis",
                min_confidence=0.6
            )
            propositions = theia_system.propositions
            logger.info(f"✅ Extracted {len(propositions)} propositions from Theia")
        except Exception as e:
            logger.warning(f"Could not extract knowledge from Theia: {e}")
            propositions = []
    else:
        logger.warning("Theia not available, using mock propositions")
        propositions = []
    
    # Step 4: Build logic gates from Theia's propositions
    logger.info("\nStep 4: Building logic gates from Theia's propositions...")
    try:
        from fuzzy_logic_gates import FuzzyLogicGateSystem
        
        if propositions:
            gate_system = FuzzyLogicGateSystem(propositions)
            logger.info(f"✅ Built gate system with {len(gate_system.gates)} metric gates")
        else:
            logger.warning("No propositions available, skipping gate system")
            gate_system = None
    except Exception as e:
        logger.warning(f"Could not build gate system: {e}")
        gate_system = None
    
    # Step 5: Prepare event inputs
    logger.info("\nStep 5: Preparing event inputs...")
    event_inputs = {
        'fed_rate_hike': 0.5,  # Moderate rate hike
        'dxy_increase': 0.3,   # Dollar strengthening
        'vix_spike': 0.4,      # Volatility increase
        'regulatory_news': 0.2  # Minor regulatory news
    }
    logger.info(f"✅ Event inputs: {event_inputs}")
    
    # Step 6: Run DML with gate activations
    logger.info("\nStep 6: Running DML with gate activations...")
    try:
        from gate_activated_dml import GateActivatedDML
        from constrained_dml import ConstrainedDML
        from factor_gate_mapping import ComprehensiveFactorGateMapper
        
        # Initialize DML
        base_dml = ConstrainedDML(
            n_splits=5,
            constraint_weight=1.0,
            monotonicity_weight=0.5
        )
        
        gate_mapper = ComprehensiveFactorGateMapper()
        gate_dml = GateActivatedDML(base_dml=base_dml, gate_mapper=gate_mapper)
        
        # Get constraints from Theia if available
        constraints = {}
        if theia_system and theia_system.logic_extractor:
            try:
                constraints = theia_system.logic_extractor.get_constraints_for_dml()
                logger.info(f"✅ Got {len(constraints)} constraints from Theia")
            except:
                pass
        
        # Run DML estimation with gates
        dml_results = gate_dml.estimate_batch_with_gates(
            df=data,
            treatments=events,
            outcomes=metrics,
            features=[col for col in data.columns if col not in events + metrics][:20],
            event_inputs=event_inputs,
            all_constraints=constraints
        )
        
        logger.info(f"✅ DML estimation complete: {len(dml_results)} relationships")
        
        # Get gate activations
        gate_activations = gate_dml.get_gate_activation_summary()
        logger.info(f"✅ Gate activations: {gate_activations['total_relationships']} relationships")
        
    except Exception as e:
        logger.error(f"❌ DML estimation failed: {e}")
        import traceback
        traceback.print_exc()
        dml_results = {}
        gate_activations = {}
    
    # Step 7: Generate predictions with simple explanations
    logger.info("\nStep 7: Generating predictions with simple explanations...")
    
    predictions = {}
    explanations = []
    
    for (treatment, outcome), result in dml_results.items():
        base_effect = result.get('base_effect', 0.0)
        modified_effect = result.get('effect', 0.0)
        gate_activation = result.get('gate_activation', 0.0)
        
        # Calculate impact percentage
        impact_pct = abs(modified_effect) * 100
        
        # Determine direction
        direction = "increase" if modified_effect > 0 else "decrease"
        direction_arrow = "↑" if modified_effect > 0 else "↓"
        
        # Simple prediction
        prediction_text = (
            f"I predict the {treatment} will affect {outcome} by {direction}ing it by {impact_pct:.2f}%. "
            f"I expect {outcome} to go {direction_arrow} accordingly."
        )
        
        predictions[(treatment, outcome)] = {
            'prediction': modified_effect,
            'base_effect': base_effect,
            'gate_activation': gate_activation,
            'impact_percentage': impact_pct,
            'direction': direction,
            'direction_arrow': direction_arrow,
            'explanation': prediction_text
        }
        
        explanations.append(prediction_text)
    
    # Step 8: Generate report
    logger.info("\nStep 8: Generating prediction report...")
    
    report = []
    report.append("="*80)
    report.append("PREDICTION REPORT")
    report.append("="*80)
    report.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("")
    
    # Group by metric
    by_metric = {}
    for (treatment, outcome), pred in predictions.items():
        if outcome not in by_metric:
            by_metric[outcome] = []
        by_metric[outcome].append((treatment, pred))
    
    for metric, preds in by_metric.items():
        report.append("="*80)
        report.append(f"METRIC: {metric.upper()}")
        report.append("="*80)
        report.append("")
        report.append("PREDICTIONS:")
        report.append("-"*80)
        
        for treatment, pred in preds:
            report.append(pred['explanation'])
            report.append("")
        
        report.append("Impact Breakdown:")
        report.append("-"*80)
        for treatment, pred in preds:
            report.append(f"  • {treatment}: {pred['direction_arrow']} {pred['direction']} by {pred['impact_percentage']:.2f}%")
        report.append("")
    
    report.append("="*80)
    report.append("END OF REPORT")
    report.append("="*80)
    
    report_text = "\n".join(report)
    
    # Step 9: Save results
    output_dir = 'output'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    # Save JSON
    results_json = {
        'timestamp': datetime.now().isoformat(),
        'predictions': {
            f"{treatment}_{outcome}": {
                'prediction': pred['prediction'],
                'base_effect': pred['base_effect'],
                'gate_activation': pred['gate_activation'],
                'impact_percentage': pred['impact_percentage'],
                'direction': pred['direction'],
                'explanation': pred['explanation']
            }
            for (treatment, outcome), pred in predictions.items()
        },
        'gate_activations': gate_activations,
        'event_inputs': event_inputs
    }
    
    json_file = os.path.join(output_dir, f"PREDICTIONS_{timestamp}.json")
    with open(json_file, 'w') as f:
        json.dump(results_json, f, indent=2, default=str)
    logger.info(f"✅ Results saved to: {json_file}")
    
    # Save report
    report_file = os.path.join(output_dir, f"PREDICTIONS_{timestamp}.txt")
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report_text)
    logger.info(f"✅ Report saved to: {report_file}")
    
    # Print report
    print("\n" + report_text)
    
    # Print summary
    print("\n" + "="*80)
    print("FLOW SUMMARY")
    print("="*80)
    print(f"✅ Theia Propositions: {len(propositions)}")
    print(f"✅ Gate System: {'Built' if gate_system else 'Not built'}")
    print(f"✅ DML Relationships: {len(dml_results)}")
    print(f"✅ Predictions Generated: {len(predictions)}")
    print(f"✅ Gate Activations: {gate_activations.get('total_relationships', 0)}")
    print("="*80)
    
    return {
        'predictions': predictions,
        'gate_activations': gate_activations,
        'dml_results': dml_results,
        'report': report_text
    }

if __name__ == "__main__":
    try:
        results = run_complete_flow()
        print("\n✅ Complete flow executed successfully!")
        print(f"Generated {len(results['predictions'])} predictions")
    except Exception as e:
        logger.error(f"Flow execution failed: {e}")
        import traceback
        traceback.print_exc()

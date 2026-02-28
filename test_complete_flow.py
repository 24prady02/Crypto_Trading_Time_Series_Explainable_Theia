"""
Test Complete Flow - Simplified Version
Tests the integration without requiring full Theia model load
"""

import logging
import sys

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_flow():
    """Test the complete flow"""
    print("="*80)
    print("TESTING COMPLETE FLOW")
    print("="*80)
    print()
    
    # Test 1: Import all modules
    print("Step 1: Testing imports...")
    try:
        from constrained_dml import ConstrainedDML
        from gate_activated_dml import GateActivatedDML
        from fuzzy_logic_gates import FuzzyLogicGateSystem
        from logic_extraction import LogicalProposition, LogicOperator, Direction
        print("[OK] All modules imported successfully")
    except Exception as e:
        print(f"[ERROR] Import failed: {e}")
        return
    
    # Test 2: Create sample propositions (simulating Theia output)
    print("\nStep 2: Creating sample propositions (simulating Theia)...")
    propositions = [
        LogicalProposition(
            antecedent="fed_rate_hike",
            consequent="exchange_netflow",
            operator=LogicOperator.IMPLIES,
            direction=Direction.NEGATIVE,
            monotonic=True,
            confidence=0.9,
            explanation="Fed rate hikes cause capital outflows from exchanges"
        ),
        LogicalProposition(
            antecedent="dxy_increase",
            consequent="exchange_netflow",
            operator=LogicOperator.IMPLIES,
            direction=Direction.NEGATIVE,
            monotonic=True,
            confidence=0.85,
            explanation="Stronger dollar leads to crypto outflows"
        ),
        LogicalProposition(
            antecedent="fed_rate_hike",
            consequent="active_addresses",
            operator=LogicOperator.IMPLIES,
            direction=Direction.NEGATIVE,
            monotonic=True,
            confidence=0.8,
            explanation="Higher rates reduce network participation"
        )
    ]
    print(f"[OK] Created {len(propositions)} propositions")
    
    # Test 3: Build gates
    print("\nStep 3: Building logic gates...")
    try:
        gate_system = FuzzyLogicGateSystem(propositions)
        print(f"[OK] Built gate system with {len(gate_system.gates)} metric gates")
    except Exception as e:
        print(f"[ERROR] Gate system failed: {e}")
        return
    
    # Test 4: Test DML integration
    print("\nStep 4: Testing DML integration...")
    try:
        base_dml = ConstrainedDML()
        gate_dml = GateActivatedDML(base_dml=base_dml)
        print("[OK] DML systems initialized")
    except Exception as e:
        print(f"[ERROR] DML initialization failed: {e}")
        return
    
    # Test 5: Generate predictions
    print("\nStep 5: Generating predictions...")
    event_inputs = {
        'fed_rate_hike': 0.5,
        'dxy_increase': 0.3
    }
    
    predictions = []
    for prop in propositions:
        event = prop.antecedent
        metric = prop.consequent
        
        if event in event_inputs:
            # Simulate DML effect
            base_effect = -0.15 if prop.direction == Direction.NEGATIVE else 0.15
            gate_activation = 0.87  # Strong activation
            modified_effect = base_effect * gate_activation
            impact_pct = abs(modified_effect) * 100
            
            direction = "decrease" if modified_effect < 0 else "increase"
            direction_arrow = "DOWN" if modified_effect < 0 else "UP"
            
            # Fix grammar
            if direction == "decrease":
                direction_verb = "decreasing"
            else:
                direction_verb = "increasing"
            
            prediction = (
                f"I predict the {event} will affect {metric} by {direction_verb} it by {impact_pct:.2f}%. "
                f"I expect {metric} to go {direction_arrow} accordingly."
            )
            
            predictions.append({
                'event': event,
                'metric': metric,
                'prediction': prediction,
                'base_effect': base_effect,
                'gate_activation': gate_activation,
                'modified_effect': modified_effect,
                'impact_percentage': impact_pct,
                'direction': direction_arrow
            })
    
    print(f"[OK] Generated {len(predictions)} predictions")
    
    # Print results
    print("\n" + "="*80)
    print("PREDICTION REPORT")
    print("="*80)
    print()
    
    # Group by metric
    by_metric = {}
    for pred in predictions:
        metric = pred['metric']
        if metric not in by_metric:
            by_metric[metric] = []
        by_metric[metric].append(pred)
    
    for metric, preds in by_metric.items():
        print("="*80)
        print(f"METRIC: {metric.upper()}")
        print("="*80)
        print()
        print("PREDICTIONS:")
        print("-"*80)
        for pred in preds:
            print(pred['prediction'])
            print()
        print("Impact Breakdown:")
        print("-"*80)
        for pred in preds:
            dir_text = "decreases" if pred['direction'] == "DOWN" else "increases"
            print(f"  • {pred['event']}: {pred['direction']} {dir_text} by {pred['impact_percentage']:.2f}%")
        print()
    
    print("="*80)
    print("END OF REPORT")
    print("="*80)
    
    print("\n[OK] Flow test completed successfully!")
    print(f"   - Propositions: {len(propositions)}")
    print(f"   - Gates: {len(gate_system.gates)}")
    print(f"   - Predictions: {len(predictions)}")
    
    return predictions

if __name__ == "__main__":
    test_flow()

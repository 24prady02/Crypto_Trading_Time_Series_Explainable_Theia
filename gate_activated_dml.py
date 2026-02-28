"""
Gate-Activated DML Estimation
Shows how logic gate activations modify causal estimates
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional, Any
import logging
from constrained_dml import ConstrainedDML
from factor_gate_mapping import ComprehensiveFactorGateMapper

logger = logging.getLogger(__name__)

class GateActivatedDML:
    """
    DML estimation where gate activations modify causal effects
    
    Flow:
    1. Events activate logic gates
    2. Gate activations modify DML estimates
    3. Final causal effect = base_effect * gate_activation
    """
    
    def __init__(self,
                 base_dml: ConstrainedDML = None,
                 gate_mapper: ComprehensiveFactorGateMapper = None):
        """
        Args:
            base_dml: Base constrained DML estimator
            gate_mapper: Factor gate mapper
        """
        self.base_dml = base_dml or ConstrainedDML()
        self.gate_mapper = gate_mapper or ComprehensiveFactorGateMapper()
        self.gate_activations = {}
        self.modified_effects = {}
    
    def estimate_with_gate_activations(self,
                                      df: pd.DataFrame,
                                      treatment: str,
                                      outcome: str,
                                      features: List[str],
                                      event_inputs: Dict[str, float],
                                      constraints: Optional[Dict[str, Any]] = None) -> Tuple[float, Dict[str, Any]]:
        """
        Estimate causal effect with gate activations modifying the result
        
        Args:
            df: DataFrame with data
            treatment: Treatment variable (event)
            outcome: Outcome variable (factor)
            features: Feature variables
            event_inputs: Dictionary of event magnitudes
            constraints: DML constraints
        
        Returns:
            (modified_effect, metadata_dict)
        """
        # Step 1: Get base DML estimate
        base_effect, ci, metrics = self.base_dml.estimate_with_constraints(
            df, treatment, outcome, features, constraints
        )
        
        # Step 2: Calculate gate activation for this relationship
        gate_activation = self._calculate_gate_activation(
            treatment, outcome, event_inputs
        )
        
        # Step 3: Modify effect based on gate activation
        # If gate is highly activated, effect is amplified
        # If gate is low, effect is dampened
        modified_effect = base_effect * gate_activation
        
        # Step 4: Store for explanation
        self.gate_activations[(treatment, outcome)] = gate_activation
        self.modified_effects[(treatment, outcome)] = {
            'base_effect': base_effect,
            'gate_activation': gate_activation,
            'modified_effect': modified_effect,
            'modification_factor': gate_activation
        }
        
        metadata = {
            'base_effect': base_effect,
            'gate_activation': gate_activation,
            'modified_effect': modified_effect,
            'ci_lower': ci[0] * gate_activation,
            'ci_upper': ci[1] * gate_activation,
            'metrics': metrics,
            'explanation': self._generate_effect_explanation(
                treatment, outcome, base_effect, gate_activation, modified_effect
            )
        }
        
        return modified_effect, metadata
    
    def _calculate_gate_activation(self,
                                   treatment: str,
                                   outcome: str,
                                   event_inputs: Dict[str, float]) -> float:
        """
        Calculate gate activation for treatment → outcome
        
        Logic:
        - If treatment is in event_inputs, use its magnitude
        - Check if treatment affects outcome (via gate_mapper)
        - Activation = event_magnitude * relationship_strength
        """
        # Check if treatment is an event
        if treatment in event_inputs:
            event_magnitude = event_inputs[treatment]
            
            # Check if this event affects this outcome
            affected_factors = self.gate_mapper.get_factors_for_event(treatment)
            
            if outcome in affected_factors:
                # Strong relationship - use high activation
                relationship_strength = 0.9
            else:
                # Weak relationship - use lower activation
                relationship_strength = 0.5
            
            activation = min(1.0, event_magnitude * relationship_strength)
            return max(0.1, activation)  # Minimum 0.1 to avoid zero effects
        
        # If treatment is not an event, check if any events affect outcome
        events_for_outcome = self.gate_mapper.get_events_for_factor(outcome)
        
        if events_for_outcome:
            # Use maximum activation from relevant events
            activations = []
            for event in events_for_outcome:
                if event in event_inputs:
                    magnitude = event_inputs[event]
                    activations.append(magnitude)
            
            if activations:
                return min(1.0, max(activations) * 0.8)
        
        # Default: moderate activation
        return 0.5
    
    def _generate_effect_explanation(self,
                                     treatment: str,
                                     outcome: str,
                                     base_effect: float,
                                     gate_activation: float,
                                     modified_effect: float) -> str:
        """Generate explanation of how gate modified the effect"""
        
        gate_name = self.gate_mapper.factor_mappings.get(outcome)
        gate_name = gate_name.gate_name if gate_name else "logic_gate"
        
        explanation = (
            f"Event '{treatment}' activates the '{gate_name}' logic gate "
            f"with activation {gate_activation:.2f}. "
            f"The base DML estimate ({base_effect:.4f}) is modified by the gate activation, "
            f"resulting in a final causal effect of {modified_effect:.4f}. "
        )
        
        if gate_activation > 0.7:
            explanation += "The gate is strongly activated, indicating a robust causal relationship."
        elif gate_activation > 0.4:
            explanation += "The gate is moderately activated, indicating a moderate causal relationship."
        else:
            explanation += "The gate is weakly activated, indicating a weak causal relationship."
        
        return explanation
    
    def estimate_batch_with_gates(self,
                                  df: pd.DataFrame,
                                  treatments: List[str],
                                  outcomes: List[str],
                                  features: List[str],
                                  event_inputs: Dict[str, float],
                                  all_constraints: Dict[Tuple[str, str], Dict[str, Any]] = None) -> Dict:
        """
        Estimate multiple causal effects with gate activations
        
        Args:
            df: DataFrame with data
            treatments: List of treatment variables (events)
            outcomes: List of outcome variables (factors)
            features: List of feature variables
            event_inputs: Dictionary of event magnitudes
            all_constraints: Dictionary of constraints
        
        Returns:
            Dictionary of results with gate activations
        """
        results = {}
        
        for treatment in treatments:
            for outcome in outcomes:
                key = (treatment, outcome)
                constraints = all_constraints.get(key) if all_constraints else None
                
                try:
                    modified_effect, metadata = self.estimate_with_gate_activations(
                        df, treatment, outcome, features, event_inputs, constraints
                    )
                    
                    results[key] = {
                        'effect': modified_effect,  # Gate-modified effect
                        'base_effect': metadata['base_effect'],
                        'gate_activation': metadata['gate_activation'],
                        'ci_lower': metadata['ci_lower'],
                        'ci_upper': metadata['ci_upper'],
                        'metrics': metadata['metrics'],
                        'explanation': metadata['explanation'],
                        'gate_modified': True
                    }
                    
                except Exception as e:
                    logger.warning(f"Failed to estimate {treatment} -> {outcome}: {e}")
                    results[key] = {
                        'effect': 0.0,
                        'base_effect': 0.0,
                        'gate_activation': 0.0,
                        'gate_modified': False,
                        'error': str(e)
                    }
        
        return results
    
    def get_gate_activation_summary(self) -> Dict[str, Any]:
        """Get summary of all gate activations"""
        summary = {
            'total_relationships': len(self.gate_activations),
            'high_activation': sum(1 for v in self.gate_activations.values() if v > 0.7),
            'medium_activation': sum(1 for v in self.gate_activations.values() if 0.4 <= v <= 0.7),
            'low_activation': sum(1 for v in self.gate_activations.values() if v < 0.4),
            'activations': self.gate_activations,
            'modified_effects': self.modified_effects
        }
        
        return summary
    
    def explain_all_gate_activations(self, event_inputs: Dict[str, float]) -> str:
        """Generate comprehensive explanation of all gate activations"""
        lines = []
        lines.append("=" * 80)
        lines.append("LOGIC GATE ACTIVATION REPORT")
        lines.append("=" * 80)
        lines.append("")
        lines.append("This report shows how events activate logic gates, which then modify")
        lines.append("causal estimates for on-chain and off-chain factors.")
        lines.append("")
        
        # Group by event
        for event, magnitude in event_inputs.items():
            lines.append(f"📊 Event: {event} (Magnitude: {magnitude:.2f})")
            lines.append("-" * 80)
            
            affected_factors = self.gate_mapper.get_factors_for_event(event)
            
            if not affected_factors:
                lines.append(f"  No factors directly affected by {event}")
                lines.append("")
                continue
            
            for factor in affected_factors:
                gate_activation = self.gate_activations.get((event, factor), 0.0)
                modified_effect = self.modified_effects.get((event, factor), {})
                
                mapping = self.gate_mapper.factor_mappings.get(factor)
                gate_name = mapping.gate_name if mapping else "unknown_gate"
                factor_type = mapping.factor_type if mapping else "unknown"
                
                lines.append(f"  Factor: {factor} ({factor_type})")
                lines.append(f"    Gate: {gate_name}")
                lines.append(f"    Activation: {gate_activation:.2f}")
                
                if modified_effect:
                    base = modified_effect.get('base_effect', 0)
                    modified = modified_effect.get('modified_effect', 0)
                    lines.append(f"    Base DML Effect: {base:.4f}")
                    lines.append(f"    Gate-Modified Effect: {modified:.4f}")
                    lines.append(f"    Modification: {((modified/base - 1) * 100):.1f}%" if base != 0 else "    Modification: N/A")
                
                lines.append("")
        
        lines.append("=" * 80)
        return "\n".join(lines)

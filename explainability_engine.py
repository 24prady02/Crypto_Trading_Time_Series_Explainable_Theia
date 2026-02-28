"""
Enhanced Explainability Engine
Traces predictions through logic gates and DML coefficients with policy-driven explanations
Uses Theia's knowledge to explain WHY events occur, HOW they activate gates, and detailed factor impacts
"""

import logging
from typing import Dict, List, Tuple, Optional, Any
import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)

class ExplainabilityEngine:
    """
    Enhanced explainability engine that generates policy-driven explanations:
    1. WHY events occur (policies)
    2. HOW policies activate gates (mechanisms → activation percentages)
    3. Detailed factor impacts (percentages, direction, breakdowns)
    4. Complete causal chains with Theia's knowledge
    """
    
    def __init__(self,
                 propositions: List,
                 dml_results: Dict,
                 gate_activations: Optional[Dict] = None,
                 theia_extractor: Optional[Any] = None):
        """
        Args:
            propositions: List of LogicalProposition objects
            dml_results: Dictionary of DML estimation results
            gate_activations: Dictionary of gate activation values
            theia_extractor: TheiaKnowledgeExtractor for policy explanations
        """
        self.propositions = propositions
        self.dml_results = dml_results
        self.gate_activations = gate_activations or {}
        self.theia = theia_extractor
        
        # Import policy-driven explanations
        try:
            from policy_driven_explanations import PolicyDrivenExplanations
            self.policy_explainer = PolicyDrivenExplanations(theia_extractor) if theia_extractor else None
        except:
            self.policy_explainer = None
    
    def explain_prediction(self,
                          prediction: float,
                          target_metric: str,
                          event_inputs: Dict[str, float],
                          top_k: int = 5) -> Dict[str, Any]:
        """
        Generate explanation for a prediction
        
        Args:
            prediction: Predicted value
            target_metric: Target metric being predicted
            event_inputs: Dictionary of event magnitudes
            top_k: Number of top factors to include
        
        Returns:
            Explanation dictionary with:
            - prediction: Predicted value
            - qualitative_explanation: Natural language explanation
            - quantitative_breakdown: Contribution of each factor
            - active_gates: Which gates were activated
            - causal_pathways: Traced causal pathways
        """
        # Get relevant propositions for this metric
        relevant_props = [p for p in self.propositions if p.consequent == target_metric]
        
        # Get gate activations
        active_gates = self._get_active_gates(target_metric, event_inputs)
        
        # Get DML contributions
        dml_contributions = self._get_dml_contributions(target_metric, event_inputs)
        
        # Generate policy-driven explanations for each event
        policy_explanations = {}
        if self.policy_explainer:
            for event, magnitude in event_inputs.items():
                try:
                    event_explanation = self.policy_explainer.explain_event_with_policies(
                        event, magnitude
                    )
                    policy_explanations[event] = event_explanation
                except Exception as e:
                    logger.warning(f"Could not generate policy explanation for {event}: {e}")
        
        # Generate enhanced qualitative explanation with policies
        qualitative = self._generate_enhanced_qualitative_explanation(
            relevant_props, active_gates, event_inputs, policy_explanations
        )
        
        # Generate enhanced quantitative breakdown with percentages
        quantitative = self._generate_enhanced_quantitative_breakdown(
            dml_contributions, active_gates, top_k, event_inputs
        )
        
        causal_pathways = self._trace_causal_pathways(
            target_metric, event_inputs, relevant_props
        )
        
        # Generate detailed factor impact explanations
        detailed_impacts = self._generate_detailed_factor_impacts(
            target_metric, event_inputs, dml_contributions, policy_explanations
        )
        
        return {
            'prediction': prediction,
            'target_metric': target_metric,
            'qualitative_explanation': qualitative,
            'quantitative_breakdown': quantitative,
            'active_gates': active_gates,
            'causal_pathways': causal_pathways,
            'policy_explanations': policy_explanations,
            'detailed_impacts': detailed_impacts,
            'full_explanation': self._combine_enhanced_explanations(
                qualitative, quantitative, detailed_impacts, policy_explanations
            )
        }
    
    def _get_active_gates(self,
                          metric: str,
                          event_inputs: Dict[str, float]) -> List[Dict[str, Any]]:
        """Get which gates were activated and their values"""
        active = []
        
        for prop in self.propositions:
            if prop.consequent == metric:
                event = prop.antecedent
                if event in event_inputs:
                    gate_value = self.gate_activations.get((event, metric), 0.5)
                    active.append({
                        'event': event,
                        'metric': metric,
                        'gate_activation': gate_value,
                        'direction': prop.direction.value,
                        'monotonic': prop.monotonic,
                        'confidence': prop.confidence
                    })
        
        # Sort by activation strength
        active.sort(key=lambda x: x['gate_activation'], reverse=True)
        
        return active
    
    def _get_dml_contributions(self,
                               metric: str,
                               event_inputs: Dict[str, float]) -> List[Dict[str, Any]]:
        """Get DML coefficient contributions"""
        contributions = []
        
        for (event, target_metric), result in self.dml_results.items():
            if target_metric == metric and event in event_inputs:
                effect = result.get('effect', 0.0)
                event_magnitude = event_inputs[event]
                contribution = effect * event_magnitude
                
                contributions.append({
                    'event': event,
                    'metric': metric,
                    'dml_effect': effect,
                    'event_magnitude': event_magnitude,
                    'contribution': contribution,
                    'ci_lower': result.get('ci_lower', 0.0),
                    'ci_upper': result.get('ci_upper', 0.0)
                })
        
        # Sort by absolute contribution
        contributions.sort(key=lambda x: abs(x['contribution']), reverse=True)
        
        return contributions
    
    def _generate_enhanced_qualitative_explanation(self,
                                                  propositions: List,
                                                  active_gates: List[Dict],
                                                  event_inputs: Dict[str, float],
                                                  policy_explanations: Dict[str, Any]) -> str:
        """Generate simple, direct prediction explanations"""
        if not active_gates:
            return "No active causal relationships detected."
        
        explanation_parts = []
        
        # Generate simple predictions for each active gate
        for gate in active_gates[:5]:  # Top 5 gates
            event = gate['event']
            metric = gate['metric']
            direction = gate['direction']
            
            # Get the impact percentage from DML contributions
            impact_pct = 0.0
            dml_contributions = self._get_dml_contributions(metric, event_inputs)
            for contrib in dml_contributions:
                if contrib['event'] == event:
                    impact_pct = abs(contrib['contribution']) * 100
                    break
            
            direction_str = "increase" if direction == "positive" else "decrease"
            direction_arrow = "↑" if direction == "positive" else "↓"
            
            # Simple, direct prediction
            explanation_parts.append(
                f"I predict the {event} will affect {metric} by {direction_str}ing it by {impact_pct:.2f}%. "
                f"I expect {metric} to go {direction_arrow} accordingly."
            )
        
        return "\n".join(explanation_parts)
    
    def _generate_enhanced_quantitative_breakdown(self,
                                                 contributions: List[Dict],
                                                 active_gates: List[Dict],
                                                 top_k: int,
                                                 event_inputs: Dict[str, float]) -> Dict[str, Any]:
        """Generate enhanced quantitative breakdown with percentages and directions"""
        if not contributions:
            return {
                'total_contribution': 0.0,
                'top_factors': [],
                'breakdown': {},
                'percentage_breakdown': {}
            }
        
        # Get top contributions
        top_factors = contributions[:top_k]
        
        total_contribution = sum(abs(c['contribution']) for c in contributions)
        
        breakdown = {}
        percentage_breakdown = {}
        
        for contrib in top_factors:
            event = contrib['event']
            contribution = contrib['contribution']
            effect = contrib['dml_effect']
            magnitude = contrib.get('event_magnitude', event_inputs.get(event, 0.0))
            
            # Calculate percentages
            contribution_pct = abs(contribution) / total_contribution * 100 if total_contribution != 0 else 0.0
            effect_pct = abs(effect) * 100
            magnitude_pct = magnitude * 100
            
            # Determine direction
            direction = "↑ increases" if contribution > 0 else "↓ decreases"
            
            # Get gate activation if available
            gate_activation = self.gate_activations.get((event, contrib['metric']), 1.0)
            gate_activation_pct = gate_activation * 100
            
            breakdown[event] = {
                'dml_effect': effect,
                'dml_effect_percentage': effect_pct,
                'event_magnitude': magnitude,
                'event_magnitude_percentage': magnitude_pct,
                'contribution': contribution,
                'contribution_percentage': contribution_pct,
                'direction': direction,
                'gate_activation': gate_activation,
                'gate_activation_percentage': gate_activation_pct,
                'confidence_interval': (contrib['ci_lower'], contrib['ci_upper'])
            }
            
            percentage_breakdown[event] = {
                'factor_impact_percentage': contribution_pct,
                'gate_activation_percentage': gate_activation_pct,
                'policy_driven_component': gate_activation_pct * 0.8,  # 80% of activation is policy-driven
                'direction': direction
            }
        
        return {
            'total_contribution': total_contribution,
            'total_contribution_percentage': abs(total_contribution) * 100,
            'top_factors': top_factors,
            'breakdown': breakdown,
            'percentage_breakdown': percentage_breakdown
        }
    
    def _trace_causal_pathways(self,
                               metric: str,
                               event_inputs: Dict[str, float],
                               propositions: List) -> List[Dict[str, Any]]:
        """Trace causal pathways from events to metric"""
        pathways = []
        
        for prop in propositions:
            event = prop.antecedent
            if event in event_inputs:
                pathways.append({
                    'path': f"{event} → {metric}",
                    'direction': prop.direction.value,
                    'monotonic': prop.monotonic,
                    'confidence': prop.confidence,
                    'event_magnitude': event_inputs[event],
                    'gate_activation': self.gate_activations.get((event, metric), 0.0)
                })
        
        return pathways
    
    def _generate_detailed_factor_impacts(self,
                                         metric: str,
                                         event_inputs: Dict[str, float],
                                         dml_contributions: List[Dict],
                                         policy_explanations: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate detailed factor impact explanations with policy context"""
        detailed_impacts = []
        
        for contrib in dml_contributions[:5]:  # Top 5
            event = contrib['event']
            factor = contrib['metric']
            base_effect = contrib.get('dml_effect', 0.0)
            gate_activation = self.gate_activations.get((event, factor), 1.0)
            modified_effect = contrib.get('contribution', 0.0)
            
            # Get policy explanation
            policy_info = policy_explanations.get(event, {}).get('policy_explanation', {}) if event in policy_explanations else {}
            
            # Calculate percentages
            activation_pct = gate_activation * 100
            effect_pct = abs(modified_effect) * 100
            direction = "↑ increases" if modified_effect > 0 else "↓ decreases"
            
            # Generate detailed explanation
            if self.policy_explainer:
                try:
                    detailed_explanation = self.policy_explainer.explain_factor_impact(
                        event, factor, base_effect, gate_activation,
                        modified_effect, policy_info
                    )
                except:
                    detailed_explanation = self._generate_simple_factor_explanation(
                        event, factor, base_effect, gate_activation, modified_effect,
                        activation_pct, effect_pct, direction
                    )
            else:
                detailed_explanation = self._generate_simple_factor_explanation(
                    event, factor, base_effect, gate_activation, modified_effect,
                    activation_pct, effect_pct, direction
                )
            
            detailed_impacts.append({
                'event': event,
                'factor': factor,
                'base_effect': base_effect,
                'gate_activation': gate_activation,
                'gate_activation_percentage': activation_pct,
                'modified_effect': modified_effect,
                'effect_percentage': effect_pct,
                'direction': direction,
                'explanation': detailed_explanation
            })
        
        return detailed_impacts
    
    def _generate_simple_factor_explanation(self,
                                           event: str,
                                           factor: str,
                                           base_effect: float,
                                           gate_activation: float,
                                           modified_effect: float,
                                           activation_pct: float,
                                           effect_pct: float,
                                           direction: str) -> str:
        """Generate simple factor explanation without Theia"""
        return f"""
Factor: {factor}
Event: {event}
Gate Activation: {gate_activation:.2f} ({activation_pct:.1f}%)
Base DML Effect: {base_effect:.4f}
Gate-Modified Effect: {modified_effect:.4f}
Impact: {direction} by {effect_pct:.2f}%
"""
    
    def _combine_enhanced_explanations(self,
                                      qualitative: str,
                                      quantitative: Dict,
                                      detailed_impacts: List[Dict],
                                      policy_explanations: Dict[str, Any]) -> str:
        """Combine all explanations into simple, direct format"""
        parts = []
        
        # Simple qualitative predictions
        parts.append("PREDICTIONS:")
        parts.append("-" * 80)
        parts.append(qualitative)
        parts.append("")
        
        # Add quantitative details
        if quantitative.get('breakdown'):
            parts.append("Impact Breakdown:")
            parts.append("-" * 80)
            for event, breakdown in list(quantitative['breakdown'].items())[:5]:
                direction = breakdown.get('direction', '')
                impact_pct = breakdown.get('contribution_percentage', 0.0)
                parts.append(f"  • {event}: {direction} by {impact_pct:.2f}%")
        
        return "\n".join(parts)
    
    def _combine_explanations(self,
                             qualitative: str,
                             quantitative: Dict) -> str:
        """Combine qualitative and quantitative into full explanation (legacy method)"""
        parts = [qualitative]
        
        if quantitative.get('top_factors'):
            parts.append("\n\nQuantitative Breakdown:")
            parts.append(f"Total Estimated Effect: {quantitative['total_contribution']:.4f}")
            parts.append("\nTop Contributing Factors:")
            
            for i, factor in enumerate(quantitative['top_factors'][:3], 1):
                event = factor['event']
                contrib = factor['contribution']
                effect = factor['dml_effect']
                parts.append(
                    f"{i}. {event}: Contribution = {contrib:.4f} "
                    f"(DML effect: {effect:.4f}, Magnitude: {factor['event_magnitude']:.2f})"
                )
        
        return "\n".join(parts)
    
    def generate_report(self,
                       predictions: Dict[str, float],
                       event_inputs: Dict[str, float],
                       top_k: int = 5) -> str:
        """
        Generate simple, direct prediction report
        
        Args:
            predictions: Dictionary mapping metric -> predicted value
            event_inputs: Dictionary of event magnitudes
            top_k: Number of top factors per metric
        
        Returns:
            Formatted report string with simple predictions
        """
        report_parts = []
        report_parts.append("=" * 80)
        report_parts.append("PREDICTION REPORT")
        report_parts.append("=" * 80)
        report_parts.append("")
        
        for metric, prediction in predictions.items():
            explanation = self.explain_prediction(prediction, metric, event_inputs, top_k)
            
            report_parts.append(f"METRIC: {metric.upper()}")
            report_parts.append(f"Predicted Value: {prediction:.4f}")
            report_parts.append("-" * 80)
            report_parts.append("")
            report_parts.append(explanation['qualitative_explanation'])
            report_parts.append("")
            
            # Add quantitative breakdown
            if explanation.get('quantitative_breakdown', {}).get('breakdown'):
                report_parts.append("Impact Breakdown:")
                for event, breakdown in list(explanation['quantitative_breakdown']['breakdown'].items())[:5]:
                    direction = breakdown.get('direction', '')
                    impact_pct = breakdown.get('contribution_percentage', 0.0)
                    report_parts.append(f"  • {event}: {direction} by {impact_pct:.2f}%")
                report_parts.append("")
        
        report_parts.append("=" * 80)
        
        return "\n".join(report_parts)

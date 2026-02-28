"""
Policy-Driven Explanation Engine
Explains WHY events occur (policies), HOW they affect activations,
and detailed factor impact breakdowns with percentages and direction
"""

import logging
from typing import Dict, List, Tuple, Optional, Any
from theia_integration import TheiaKnowledgeExtractor

logger = logging.getLogger(__name__)

class PolicyDrivenExplanations:
    """
    Generates detailed policy-driven explanations:
    1. WHY events occur (what policies led to them)
    2. HOW policies affect gate activations
    3. Detailed factor impact breakdowns (percentages, increase/decrease)
    4. Theia's comprehensive explanation engine
    """
    
    def __init__(self, theia_extractor: TheiaKnowledgeExtractor):
        """
        Args:
            theia_extractor: TheiaKnowledgeExtractor instance
        """
        self.theia = theia_extractor
        self.policy_contexts = {}
        self.activation_explanations = {}
    
    def explain_event_with_policies(self,
                                   event: str,
                                   event_magnitude: float,
                                   context: Optional[str] = None) -> Dict[str, Any]:
        """
        Explain WHY an event occurred (policies) and HOW it affects activations
        
        Args:
            event: Event name (e.g., 'fed_rate_hike')
            event_magnitude: Magnitude of the event
            context: Optional context
        
        Returns:
            Dictionary with policy explanation and activation reasoning
        """
        logger.info(f"Explaining event '{event}' with policy context...")
        
        # Get Theia's explanation of why the event occurred
        policy_explanation = self._get_policy_explanation(event, event_magnitude, context)
        
        # Get activation explanation
        activation_explanation = self._get_activation_explanation(
            event, event_magnitude, policy_explanation
        )
        
        return {
            'event': event,
            'magnitude': event_magnitude,
            'policy_explanation': policy_explanation,
            'activation_explanation': activation_explanation,
            'full_explanation': self._combine_event_explanation(
                event, event_magnitude, policy_explanation, activation_explanation
            )
        }
    
    def _get_policy_explanation(self,
                                event: str,
                                magnitude: float,
                                context: Optional[str] = None) -> Dict[str, Any]:
        """
        Get Theia's explanation of WHY the event occurred (policies)
        """
        if not self.theia or not self.theia.model:
            # Mock response
            return {
                'policies': ['Inflation control', 'Economic stabilization'],
                'reasoning': f"Mock: {event} occurred due to policy decisions",
                'policy_details': "Federal Reserve raised rates to control inflation"
            }
        
        prompt = f"""You are Theia, an AI with comprehensive knowledge of economic policies and cryptocurrency markets.

Event: {event}
Magnitude: {magnitude}
{context if context else ''}

Explain in detail:

1. WHAT policies or economic conditions led to this event?
2. WHY did policymakers take these actions?
3. WHAT were the specific policy goals?
4. HOW does the magnitude ({magnitude}) reflect the policy stance?

Provide a clear English explanation showing:
- The policy context (e.g., inflation, employment, economic growth)
- The specific policy actions taken
- The reasoning behind the magnitude
- How this connects to broader economic conditions

Format your response as a detailed explanation paragraph.
"""
        
        try:
            inputs = self.theia.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
            inputs = {k: v.to(self.theia.device) for k, v in inputs.items()}
            
            with self.theia.model.eval():
                outputs = self.theia.model.generate(
                    **inputs,
                    max_new_tokens=400,
                    temperature=0.4,
                    do_sample=True
                )
            
            explanation = self.theia.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Extract policy details
            policies = self._extract_policies(explanation)
            
            return {
                'policies': policies,
                'reasoning': explanation,
                'policy_details': self._extract_policy_details(explanation),
                'magnitude_reasoning': self._extract_magnitude_reasoning(explanation, magnitude)
            }
            
        except Exception as e:
            logger.error(f"Error getting policy explanation: {e}")
            return {
                'policies': ['Unknown'],
                'reasoning': f"Error: {str(e)}",
                'policy_details': "Unable to extract policy details"
            }
    
    def _extract_policies(self, explanation: str) -> List[str]:
        """Extract policy names from explanation"""
        # Look for common policy terms
        policy_keywords = [
            'inflation', 'employment', 'economic growth', 'monetary policy',
            'fiscal policy', 'regulatory', 'market stability', 'financial stability'
        ]
        
        policies = []
        explanation_lower = explanation.lower()
        
        for keyword in policy_keywords:
            if keyword in explanation_lower:
                policies.append(keyword.title())
        
        return policies if policies else ['Economic Policy']
    
    def _extract_policy_details(self, explanation: str) -> str:
        """Extract detailed policy information"""
        # Take first 300 characters as policy details
        sentences = explanation.split('.')
        policy_sentences = [s.strip() for s in sentences[:3] if s.strip()]
        return '. '.join(policy_sentences) + '.' if policy_sentences else explanation[:200]
    
    def _extract_magnitude_reasoning(self, explanation: str, magnitude: float) -> str:
        """Extract reasoning about magnitude"""
        if magnitude > 0.7:
            return f"The magnitude of {magnitude:.2f} indicates a strong policy response, suggesting significant economic concerns or policy priorities."
        elif magnitude > 0.4:
            return f"The magnitude of {magnitude:.2f} indicates a moderate policy response, reflecting balanced policy considerations."
        else:
            return f"The magnitude of {magnitude:.2f} indicates a cautious policy response, suggesting measured policy adjustments."
    
    def _get_activation_explanation(self,
                                   event: str,
                                   magnitude: float,
                                   policy_explanation: Dict[str, Any]) -> Dict[str, Any]:
        """
        Explain HOW policies affect gate activations
        """
        if not self.theia or not self.theia.model:
            return {
                'activation': 0.8,
                'reasoning': f"Mock: Policies lead to activation of {0.8}",
                'policy_to_activation': "Policy decisions create market mechanisms that activate gates"
            }
        
        policies_str = ', '.join(policy_explanation.get('policies', []))
        
        prompt = f"""You are Theia, explaining how policy decisions create market mechanisms that activate logic gates.

Event: {event}
Event Magnitude: {magnitude}
Policies: {policies_str}
Policy Reasoning: {policy_explanation.get('reasoning', '')[:200]}

Explain:

1. HOW do these policies create market mechanisms?
2. WHY does this lead to gate activation?
3. WHAT is the connection between policy magnitude and activation strength?
4. HOW does the activation value ({magnitude * 0.9:.2f} estimated) reflect the policy impact?

Provide a clear explanation showing the chain:
Policies → Market Mechanisms → Gate Activation

Format as a detailed explanation.
"""
        
        try:
            inputs = self.theia.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
            inputs = {k: v.to(self.theia.device) for k, v in inputs.items()}
            
            with self.theia.model.eval():
                outputs = self.theia.model.generate(
                    **inputs,
                    max_new_tokens=300,
                    temperature=0.4,
                    do_sample=True
                )
            
            explanation = self.theia.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Calculate activation based on magnitude and policy strength
            activation = min(1.0, magnitude * 0.9)  # Policy-driven activation
            
            return {
                'activation': activation,
                'reasoning': explanation,
                'policy_to_activation': self._extract_policy_activation_chain(explanation),
                'magnitude_impact': f"Policy magnitude {magnitude:.2f} → Activation {activation:.2f}"
            }
            
        except Exception as e:
            logger.error(f"Error getting activation explanation: {e}")
            return {
                'activation': magnitude * 0.8,
                'reasoning': f"Error: {str(e)}",
                'policy_to_activation': "Unable to extract"
            }
    
    def _extract_policy_activation_chain(self, explanation: str) -> str:
        """Extract the policy → activation chain"""
        # Look for chain patterns
        if '→' in explanation:
            return explanation.split('→')[0] + '→ Gate Activation'
        return "Policies create market mechanisms → Gate Activation"
    
    def explain_factor_impact(self,
                            event: str,
                            factor: str,
                            base_effect: float,
                            gate_activation: float,
                            modified_effect: float,
                            policy_explanation: Dict[str, Any]) -> str:
        """
        Explain detailed factor impact with percentages and direction
        
        Shows:
        - WHY the factor is affected (policy → mechanism → factor)
        - HOW MUCH it's affected (percentages)
        - DIRECTION (increase/decrease)
        - BREAKDOWN of the impact
        """
        # Calculate percentages
        activation_percentage = gate_activation * 100
        effect_percentage = abs(modified_effect) * 100
        modification_percentage = abs((modified_effect / base_effect - 1) * 100) if base_effect != 0 else 0
        
        # Determine direction
        direction = "increases" if modified_effect > 0 else "decreases"
        direction_symbol = "↑" if modified_effect > 0 else "↓"
        
        # Get Theia's explanation
        if not self.theia or not self.theia.model:
            theia_reasoning = f"Mock: {event} affects {factor} through market mechanisms"
        else:
            theia_reasoning = self._get_factor_impact_reasoning(
                event, factor, policy_explanation, modified_effect
            )
        
        explanation = f"""
================================================================================
DETAILED FACTOR IMPACT EXPLANATION
================================================================================

EVENT: {event}
FACTOR: {factor}

-------------------------------------------------------------------------------
1. POLICY CONTEXT (Why the Event Occurred)
-------------------------------------------------------------------------------

{policy_explanation.get('reasoning', 'No policy explanation available')}

Specific Policies: {', '.join(policy_explanation.get('policies', []))}
Policy Magnitude Reasoning: {policy_explanation.get('magnitude_reasoning', '')}

-------------------------------------------------------------------------------
2. GATE ACTIVATION (How Policies Create Mechanisms)
-------------------------------------------------------------------------------

Gate Activation: {gate_activation:.2f} ({activation_percentage:.1f}%)

The policies described above create market mechanisms that activate the logic 
gate with {activation_percentage:.1f}% strength. This activation reflects:

{policy_explanation.get('activation_explanation', {}).get('reasoning', 'Policy-driven mechanism activation')}

Policy → Mechanism Chain:
{policy_explanation.get('activation_explanation', {}).get('policy_to_activation', 'Policies → Market Mechanisms → Gate Activation')}

-------------------------------------------------------------------------------
3. FACTOR IMPACT BREAKDOWN (Detailed Analysis)
-------------------------------------------------------------------------------

Theia's Explanation:
{theia_reasoning}

Impact Direction: {direction_symbol} {direction.upper()}
  - The factor {direction} by {effect_percentage:.2f}% due to the event
  - This represents a {direction} in the factor value

Quantitative Breakdown:
  • Base DML Effect: {base_effect:.4f}
  • Gate Activation: {gate_activation:.2f} ({activation_percentage:.1f}%)
  • Gate-Modified Effect: {modified_effect:.4f}
  • Modification Impact: {modification_percentage:.1f}% {'reduction' if modified_effect < base_effect else 'amplification'}

Percentage Impact on Factor:
  • Direct Impact: {effect_percentage:.2f}%
  • Activation Contribution: {activation_percentage:.1f}%
  • Policy-Driven Component: {activation_percentage * 0.8:.1f}%

-------------------------------------------------------------------------------
4. COMPLETE CAUSAL CHAIN
-------------------------------------------------------------------------------

Policies → {event} (magnitude: {policy_explanation.get('magnitude', 0):.2f})
    ↓
Market Mechanisms Activated
    ↓
Gate Activation: {gate_activation:.2f} ({activation_percentage:.1f}%)
    ↓
Factor Impact: {factor} {direction_symbol} by {effect_percentage:.2f}%
    ↓
Final Effect: {modified_effect:.4f}

-------------------------------------------------------------------------------
5. SUMMARY
-------------------------------------------------------------------------------

The {event} event occurred because of {', '.join(policy_explanation.get('policies', ['policy decisions']))}. 
These policies created market mechanisms that activated the logic gate with 
{activation_percentage:.1f}% strength. This activation caused the {factor} 
factor to {direction} by {effect_percentage:.2f}%, with a final causal effect 
of {modified_effect:.4f}.

The breakdown shows:
- Policy-driven activation: {activation_percentage:.1f}%
- Factor impact magnitude: {effect_percentage:.2f}%
- Direction: {direction_symbol} ({direction})

================================================================================
"""
        
        return explanation
    
    def _get_factor_impact_reasoning(self,
                                    event: str,
                                    factor: str,
                                    policy_explanation: Dict[str, Any],
                                    effect: float) -> str:
        """Get Theia's detailed reasoning about factor impact"""
        
        direction = "increases" if effect > 0 else "decreases"
        policies_str = ', '.join(policy_explanation.get('policies', []))
        
        prompt = f"""You are Theia, explaining how policy-driven events affect specific factors.

Event: {event}
Factor: {factor}
Effect Direction: {direction}
Effect Magnitude: {abs(effect):.4f}
Policies: {policies_str}

Explain in detail:

1. HOW do the policies ({policies_str}) create mechanisms that affect {factor}?
2. WHY does {factor} {direction} when {event} occurs?
3. WHAT is the specific causal pathway from policies to {factor}?
4. HOW does the magnitude ({abs(effect):.4f}) reflect the policy impact?

Provide a clear, detailed English explanation showing the complete chain from 
policies to factor impact.
"""
        
        try:
            inputs = self.theia.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
            inputs = {k: v.to(self.theia.device) for k, v in inputs.items()}
            
            with self.theia.model.eval():
                outputs = self.theia.model.generate(
                    **inputs,
                    max_new_tokens=400,
                    temperature=0.4,
                    do_sample=True
                )
            
            reasoning = self.theia.tokenizer.decode(outputs[0], skip_special_tokens=True)
            return reasoning
            
        except Exception as e:
            logger.error(f"Error getting factor impact reasoning: {e}")
            return f"Error generating reasoning: {str(e)}"
    
    def _combine_event_explanation(self,
                                  event: str,
                                  magnitude: float,
                                  policy_explanation: Dict[str, Any],
                                  activation_explanation: Dict[str, Any]) -> str:
        """Combine all explanations into comprehensive format"""
        
        activation = activation_explanation.get('activation', 0.0)
        activation_pct = activation * 100
        
        return f"""
================================================================================
EVENT EXPLANATION: {event.upper()}
================================================================================

Event Magnitude: {magnitude:.2f}

-------------------------------------------------------------------------------
WHY THIS EVENT OCCURRED (Policy Context)
-------------------------------------------------------------------------------

{policy_explanation.get('reasoning', 'No explanation available')}

Policies Involved: {', '.join(policy_explanation.get('policies', []))}

Policy Details:
{policy_explanation.get('policy_details', '')}

Magnitude Reasoning:
{policy_explanation.get('magnitude_reasoning', '')}

-------------------------------------------------------------------------------
HOW POLICIES AFFECT GATE ACTIVATION
-------------------------------------------------------------------------------

Gate Activation: {activation:.2f} ({activation_pct:.1f}%)

{activation_explanation.get('reasoning', 'No activation explanation')}

Policy → Activation Chain:
{activation_explanation.get('policy_to_activation', 'Policies → Market Mechanisms → Gate Activation')}

{activation_explanation.get('magnitude_impact', '')}

================================================================================
"""
    
    def generate_comprehensive_factor_report(self,
                                            event: str,
                                            event_magnitude: float,
                                            factors: List[str],
                                            dml_results: Dict[Tuple[str, str], Dict[str, Any]],
                                            context: Optional[str] = None) -> str:
        """
        Generate comprehensive report for all factors with policy-driven explanations
        """
        # Get event explanation
        event_explanation = self.explain_event_with_policies(event, event_magnitude, context)
        
        # Build report
        lines = []
        lines.append("=" * 80)
        lines.append("COMPREHENSIVE POLICY-DRIVEN FACTOR IMPACT REPORT")
        lines.append("=" * 80)
        lines.append("")
        lines.append(event_explanation['full_explanation'])
        lines.append("")
        
        lines.append("=" * 80)
        lines.append("DETAILED FACTOR IMPACT ANALYSIS")
        lines.append("=" * 80)
        lines.append("")
        
        # Sort factors by impact magnitude
        factor_impacts = []
        for factor in factors:
            key = (event, factor)
            if key in dml_results:
                result = dml_results[key]
                impact = abs(result.get('effect', 0))
                factor_impacts.append((factor, impact, result))
        
        factor_impacts.sort(key=lambda x: x[1], reverse=True)
        
        # Generate explanation for each factor
        for factor, impact, result in factor_impacts:
            base_effect = result.get('base_effect', result.get('effect', 0))
            gate_activation = result.get('gate_activation', 1.0)
            modified_effect = result.get('effect', 0)
            
            factor_explanation = self.explain_factor_impact(
                event, factor, base_effect, gate_activation, 
                modified_effect, event_explanation['policy_explanation']
            )
            
            lines.append(factor_explanation)
            lines.append("")
        
        lines.append("=" * 80)
        lines.append("END OF REPORT")
        lines.append("=" * 80)
        
        return "\n".join(lines)

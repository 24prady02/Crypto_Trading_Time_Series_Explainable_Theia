"""
Theia-Explained Estimation System
Uses Theia's logical decomposition and English explanations to explain factor selection
and link them to the estimation algorithm
"""

import logging
from typing import Dict, List, Tuple, Optional, Any
from theia_integration import TheiaKnowledgeExtractor
from logic_extraction import LogicExtractor, LogicalProposition

logger = logging.getLogger(__name__)

class TheiaExplainedEstimation:
    """
    Uses Theia's world knowledge composition to explain:
    1. WHY certain factors are selected from many possible factors
    2. HOW Theia's logical decomposition helps understand factor importance
    3. Links Theia's English explanations to estimation algorithm results
    """
    
    def __init__(self, theia_extractor: TheiaKnowledgeExtractor):
        """
        Args:
            theia_extractor: TheiaKnowledgeExtractor instance
        """
        self.theia = theia_extractor
        self.logic_extractor = LogicExtractor(theia_extractor) if theia_extractor else None
        self.factor_explanations = {}
        self.selection_reasoning = {}
    
    def explain_factor_selection(self,
                                all_factors: List[str],
                                selected_factors: List[str],
                                event: str,
                                context: Optional[str] = None) -> Dict[str, Any]:
        """
        Use Theia's knowledge to explain WHY these factors were selected
        
        Args:
            all_factors: All possible factors (on-chain, off-chain, technical, macro)
            selected_factors: Factors that were actually selected/used
            event: Event that triggered the analysis
            context: Optional context
        
        Returns:
            Dictionary with:
            - selected_factors: List of selected factors
            - selection_reasoning: Theia's explanation for each selection
            - excluded_factors: Factors not selected and why
            - logical_decomposition: Theia's logical reasoning
        """
        logger.info(f"Explaining factor selection for event '{event}' using Theia's knowledge...")
        
        # Step 1: Ask Theia about each factor's relevance to the event
        factor_relevance = {}
        for factor in all_factors:
            try:
                # Probe Theia: "Is [factor] relevant for understanding [event]?"
                relevance = self._probe_factor_relevance(event, factor, context)
                factor_relevance[factor] = relevance
            except Exception as e:
                logger.warning(f"Could not probe relevance for {factor}: {e}")
                factor_relevance[factor] = {'relevant': False, 'reasoning': 'Error probing'}
        
        # Step 2: Get Theia's logical decomposition for selected factors
        selection_reasoning = {}
        for factor in selected_factors:
            reasoning = self._get_theia_reasoning_for_factor(event, factor, context)
            selection_reasoning[factor] = reasoning
        
        # Step 3: Explain why other factors were excluded
        excluded_factors = {}
        for factor in all_factors:
            if factor not in selected_factors:
                exclusion_reason = self._explain_factor_exclusion(
                    event, factor, factor_relevance.get(factor, {})
                )
                excluded_factors[factor] = exclusion_reason
        
        # Step 4: Get Theia's logical decomposition (composition of world knowledge)
        logical_decomposition = self._get_logical_decomposition(
            event, selected_factors, context
        )
        
        result = {
            'selected_factors': selected_factors,
            'selection_reasoning': selection_reasoning,
            'excluded_factors': excluded_factors,
            'logical_decomposition': logical_decomposition,
            'factor_relevance_scores': {
                f: v.get('relevance_score', 0.0) 
                for f, v in factor_relevance.items()
            }
        }
        
        self.selection_reasoning[event] = result
        return result
    
    def _probe_factor_relevance(self,
                                event: str,
                                factor: str,
                                context: Optional[str] = None) -> Dict[str, Any]:
        """
        Probe Theia: "Is this factor relevant for understanding this event?"
        
        Uses Theia's world knowledge to assess relevance
        """
        if not self.theia or not self.theia.model:
            # Mock response
            return {
                'relevant': factor in ['exchange_netflow', 'active_addresses', 'fear_greed_index'],
                'relevance_score': 0.7 if factor in ['exchange_netflow', 'active_addresses'] else 0.3,
                'reasoning': f"Mock: {factor} may be relevant for {event}"
            }
        
        # Construct prompt for Theia
        prompt = f"""You are an expert in cryptocurrency market analysis with deep knowledge of causal relationships.

Event: {event}
Factor: {factor}
{context if context else ''}

Question: Is {factor} relevant for understanding the causal impact of {event} on cryptocurrency markets?

Please provide:
1. Is it relevant? (Yes/No)
2. Relevance score (0.0 to 1.0)
3. Brief reasoning explaining why this factor matters (or doesn't) for this event
4. How this factor connects to the event in the causal chain

Format:
RELEVANT: [Yes/No]
SCORE: [0.0-1.0]
REASONING: [your explanation]
"""
        
        try:
            # Get Theia's response
            inputs = self.theia.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
            inputs = {k: v.to(self.theia.device) for k, v in inputs.items()}
            
            with self.theia.model.eval():
                outputs = self.theia.model.generate(
                    **inputs,
                    max_new_tokens=256,
                    temperature=0.3,
                    do_sample=True
                )
            
            response = self.theia.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Parse response
            return self._parse_relevance_response(response, factor, event)
            
        except Exception as e:
            logger.error(f"Error probing relevance: {e}")
            return {
                'relevant': False,
                'relevance_score': 0.0,
                'reasoning': f"Error: {str(e)}"
            }
    
    def _parse_relevance_response(self, response: str, factor: str, event: str) -> Dict[str, Any]:
        """Parse Theia's relevance response"""
        response_lower = response.lower()
        
        relevant = 'relevant: yes' in response_lower or 'yes' in response_lower[:100]
        
        # Extract score
        score = 0.5
        if 'score:' in response_lower:
            try:
                score_str = response_lower.split('score:')[1].split()[0]
                score = float(score_str)
            except:
                pass
        
        # Extract reasoning
        reasoning = response
        if 'reasoning:' in response_lower:
            reasoning = response.split('REASONING:')[1] if 'REASONING:' in response else response
        
        return {
            'relevant': relevant,
            'relevance_score': score,
            'reasoning': reasoning.strip(),
            'raw_response': response
        }
    
    def _get_theia_reasoning_for_factor(self,
                                        event: str,
                                        factor: str,
                                        context: Optional[str] = None) -> Dict[str, Any]:
        """
        Get Theia's detailed reasoning for why this factor is important
        
        Uses Theia's logical decomposition of world knowledge
        """
        if not self.theia or not self.theia.model:
            return {
                'importance': 'high',
                'reasoning': f"Mock: {factor} is important for {event}",
                'causal_chain': f"{event} → {factor} → price"
            }
        
        prompt = f"""You are an expert in cryptocurrency market analysis with comprehensive world knowledge.

Event: {event}
Selected Factor: {factor}
{context if context else ''}

Explain using your logical decomposition of world knowledge:

1. WHY is {factor} important for understanding {event}'s impact?
2. HOW does {event} causally connect to {factor}?
3. WHAT is the logical chain of reasoning?
4. WHAT makes this factor more relevant than other similar factors?

Provide a clear English explanation that shows your logical decomposition of:
- Market mechanisms
- Causal pathways
- Temporal relationships
- Economic principles

Format your response as a clear explanation paragraph.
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
            
            return {
                'importance': 'high',
                'reasoning': reasoning,
                'causal_chain': self._extract_causal_chain(reasoning),
                'logical_decomposition': self._extract_logical_decomposition(reasoning)
            }
            
        except Exception as e:
            logger.error(f"Error getting Theia reasoning: {e}")
            return {
                'importance': 'medium',
                'reasoning': f"Error: {str(e)}",
                'causal_chain': f"{event} → {factor}",
                'logical_decomposition': "Unable to extract"
            }
    
    def _extract_causal_chain(self, reasoning: str) -> str:
        """Extract causal chain from reasoning"""
        # Look for patterns like "A → B → C"
        import re
        patterns = re.findall(r'[\w\s]+→[\w\s]+', reasoning)
        if patterns:
            return patterns[0]
        return "Event → Factor → Outcome"
    
    def _extract_logical_decomposition(self, reasoning: str) -> str:
        """Extract logical decomposition elements"""
        # Look for key phrases indicating logical structure
        key_phrases = [
            'because', 'due to', 'as a result', 'leads to', 
            'causes', 'influences', 'affects', 'mechanism'
        ]
        
        sentences = reasoning.split('.')
        logical_sentences = [
            s.strip() for s in sentences 
            if any(phrase in s.lower() for phrase in key_phrases)
        ]
        
        return '. '.join(logical_sentences[:3]) if logical_sentences else reasoning[:200]
    
    def _explain_factor_exclusion(self,
                                  event: str,
                                  factor: str,
                                  relevance_info: Dict[str, Any]) -> Dict[str, Any]:
        """Explain why a factor was excluded"""
        relevance_score = relevance_info.get('relevance_score', 0.0)
        reasoning = relevance_info.get('reasoning', 'Not analyzed')
        
        if relevance_score < 0.3:
            reason = "Low relevance score from Theia's knowledge base"
        elif relevance_score < 0.5:
            reason = "Moderate relevance, but other factors more important"
        else:
            reason = "Relevant but not selected due to data availability or model constraints"
        
        return {
            'excluded': True,
            'relevance_score': relevance_score,
            'exclusion_reason': reason,
            'theia_reasoning': reasoning
        }
    
    def _get_logical_decomposition(self,
                                   event: str,
                                   selected_factors: List[str],
                                   context: Optional[str] = None) -> str:
        """
        Get Theia's logical decomposition showing how world knowledge
        composes to explain factor selection
        
        This is the KEY: How Theia's world knowledge helps understand
        which factors matter and why
        """
        if not self.theia or not self.theia.model:
            return f"Mock: {event} affects {', '.join(selected_factors)} through market mechanisms"
        
        prompt = f"""You are Theia, an AI with comprehensive world knowledge about cryptocurrency markets.

Event: {event}
Selected Factors: {', '.join(selected_factors)}
{context if context else ''}

Using your logical decomposition of world knowledge, explain:

1. HOW does your world knowledge composition help identify these factors?
2. WHAT logical reasoning connects {event} to these specific factors?
3. WHY are these factors more important than others?
4. WHAT market mechanisms, economic principles, and causal relationships
   from your knowledge base support this factor selection?

Show your logical decomposition process:
- Step 1: Understanding the event
- Step 2: Identifying relevant market mechanisms
- Step 3: Mapping to on-chain/off-chain indicators
- Step 4: Selecting most informative factors
- Step 5: Explaining the causal chain

Provide a comprehensive English explanation showing how your world knowledge
composes to explain factor selection.
"""
        
        try:
            inputs = self.theia.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
            inputs = {k: v.to(self.theia.device) for k, v in inputs.items()}
            
            with self.theia.model.eval():
                outputs = self.theia.model.generate(
                    **inputs,
                    max_new_tokens=500,
                    temperature=0.4,
                    do_sample=True
                )
            
            decomposition = self.theia.tokenizer.decode(outputs[0], skip_special_tokens=True)
            return decomposition
            
        except Exception as e:
            logger.error(f"Error getting logical decomposition: {e}")
            return f"Error: {str(e)}"
    
    def link_theia_to_estimation(self,
                                 event: str,
                                 factor: str,
                                 dml_result: Dict[str, Any],
                                 theia_knowledge: Optional[Dict] = None) -> str:
        """
        Link Theia's English explanation to the estimation algorithm result
        
        Creates a bridge between:
        - Theia's qualitative knowledge (English explanations)
        - DML's quantitative estimates (numbers)
        """
        # Get Theia's explanation
        if theia_knowledge:
            theia_explanation = theia_knowledge.get('explanation', '')
        else:
            theia_explanation = self._get_theia_reasoning_for_factor(event, factor).get('reasoning', '')
        
        # Get DML result
        effect = dml_result.get('effect', 0.0)
        ci_lower = dml_result.get('ci_lower', 0.0)
        ci_upper = dml_result.get('ci_upper', 0.0)
        gate_activation = dml_result.get('gate_activation', 1.0)
        
        # Create linked explanation
        explanation = f"""
================================================================================
THEIA KNOWLEDGE → ESTIMATION ALGORITHM LINK
================================================================================

EVENT: {event}
FACTOR: {factor}

-------------------------------------------------------------------------------
1. THEIA'S WORLD KNOWLEDGE (Qualitative Understanding)
-------------------------------------------------------------------------------

{theia_explanation}

-------------------------------------------------------------------------------
2. ESTIMATION ALGORITHM RESULT (Quantitative Measurement)
-------------------------------------------------------------------------------

Causal Effect (θ): {effect:.4f}
Confidence Interval: [{ci_lower:.4f}, {ci_upper:.4f}]
Gate Activation: {gate_activation:.2f}

-------------------------------------------------------------------------------
3. LINKED EXPLANATION (How Knowledge → Algorithm)
-------------------------------------------------------------------------------

Theia's world knowledge identifies that {event} affects {factor} through 
the mechanism described above. The estimation algorithm (DML) quantifies 
this relationship, finding a causal effect of {effect:.4f}.

The gate activation of {gate_activation:.2f} indicates that Theia's logical 
decomposition suggests this relationship is {'strongly' if gate_activation > 0.7 else 'moderately' if gate_activation > 0.4 else 'weakly'} 
active in the current market context.

This quantitative estimate ({effect:.4f}) validates and quantifies Theia's 
qualitative understanding, providing both:
- WHY it matters (Theia's explanation)
- HOW MUCH it matters (DML's estimate)

================================================================================
"""
        
        return explanation
    
    def generate_comprehensive_explanation(self,
                                          event: str,
                                          selected_factors: List[str],
                                          all_factors: List[str],
                                          dml_results: Dict[Tuple[str, str], Dict[str, Any]],
                                          theia_knowledge: Optional[Dict] = None) -> str:
        """
        Generate comprehensive explanation linking:
        1. Theia's factor selection reasoning
        2. Theia's logical decomposition
        3. Estimation algorithm results
        4. English explanations for each factor
        """
        # Step 1: Factor selection explanation
        selection_explanation = self.explain_factor_selection(
            all_factors, selected_factors, event
        )
        
        # Step 2: Build comprehensive report
        lines = []
        lines.append("=" * 80)
        lines.append("THEIA KNOWLEDGE COMPOSITION → ESTIMATION ALGORITHM")
        lines.append("=" * 80)
        lines.append("")
        lines.append(f"Event: {event}")
        lines.append(f"Selected Factors: {len(selected_factors)} of {len(all_factors)} total factors")
        lines.append("")
        
        # Theia's logical decomposition
        lines.append("=" * 80)
        lines.append("THEIA'S LOGICAL DECOMPOSITION (World Knowledge Composition)")
        lines.append("=" * 80)
        lines.append("")
        lines.append(selection_explanation['logical_decomposition'])
        lines.append("")
        
        # Factor selection reasoning
        lines.append("=" * 80)
        lines.append("FACTOR SELECTION REASONING")
        lines.append("=" * 80)
        lines.append("")
        
        for factor in selected_factors:
            reasoning = selection_explanation['selection_reasoning'].get(factor, {})
            lines.append(f"📊 Factor: {factor}")
            lines.append("-" * 80)
            lines.append(f"Importance: {reasoning.get('importance', 'unknown')}")
            lines.append("")
            lines.append("Theia's Reasoning:")
            lines.append(reasoning.get('reasoning', 'No reasoning available'))
            lines.append("")
            lines.append(f"Causal Chain: {reasoning.get('causal_chain', 'Unknown')}")
            lines.append("")
            
            # Link to estimation
            dml_key = (event, factor)
            if dml_key in dml_results:
                dml_result = dml_results[dml_key]
                linked_explanation = self.link_theia_to_estimation(
                    event, factor, dml_result, theia_knowledge
                )
                lines.append(linked_explanation)
                lines.append("")
        
        # Excluded factors
        lines.append("=" * 80)
        lines.append("EXCLUDED FACTORS (Why Not Selected)")
        lines.append("=" * 80)
        lines.append("")
        
        excluded = selection_explanation['excluded_factors']
        for factor, exclusion_info in list(excluded.items())[:10]:  # Top 10
            lines.append(f"❌ {factor}")
            lines.append(f"   Relevance Score: {exclusion_info.get('relevance_score', 0):.2f}")
            lines.append(f"   Reason: {exclusion_info.get('exclusion_reason', 'Unknown')}")
            lines.append("")
        
        lines.append("=" * 80)
        lines.append("SUMMARY")
        lines.append("=" * 80)
        lines.append("")
        lines.append("Theia's world knowledge composition helps identify which factors matter")
        lines.append("by decomposing the event into logical components and mapping them to")
        lines.append("market mechanisms. The estimation algorithm then quantifies these")
        lines.append("relationships, providing both qualitative understanding (Theia) and")
        lines.append("quantitative measurement (DML).")
        lines.append("")
        
        return "\n".join(lines)

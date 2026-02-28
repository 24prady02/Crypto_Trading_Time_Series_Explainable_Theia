"""
Logic Extraction Module
Converts implicit knowledge from Theia into explicit logical propositions
"""

import logging
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
from enum import Enum

logger = logging.getLogger(__name__)

class LogicOperator(Enum):
    """Logical operators"""
    EXISTS = "exists"
    IMPLIES = "implies"  # →
    AND = "and"
    OR = "or"
    NOT = "not"

class Direction(Enum):
    """Direction of causal effect"""
    POSITIVE = "positive"  # ↑
    NEGATIVE = "negative"  # ↓
    UNKNOWN = "unknown"

@dataclass
class LogicalProposition:
    """
    Represents a logical proposition extracted from Theia
    
    Example: FedRateHike → ExchangeOutflow (positive, monotonic)
    """
    antecedent: str  # Event (e.g., "FedRateHike")
    consequent: str  # Metric (e.g., "ExchangeOutflow")
    operator: LogicOperator  # Usually IMPLIES
    direction: Direction  # POSITIVE or NEGATIVE
    monotonic: bool  # Is effect monotonic?
    confidence: float  # Confidence [0, 1]
    explanation: str  # Natural language explanation
    
    def __str__(self):
        direction_symbol = "↑" if self.direction == Direction.POSITIVE else "↓"
        mono_str = " (monotonic)" if self.monotonic else ""
        return f"{self.antecedent} → {self.consequent} {direction_symbol}{mono_str} (conf: {self.confidence:.2f})"

class LogicExtractor:
    """
    Extracts explicit logical rules from Theia's implicit knowledge
    
    Converts Theia's causal knowledge into propositional logic statements
    that can be used to constrain DML estimation and guide LSTM gates.
    """
    
    def __init__(self, theia_extractor):
        """
        Initialize logic extractor
        
        Args:
            theia_extractor: TheiaKnowledgeExtractor instance
        """
        self.theia = theia_extractor
        self.propositions: List[LogicalProposition] = []
    
    def extract_propositions(self,
                            events: List[str],
                            metrics: List[str],
                            context: Optional[str] = None,
                            min_confidence: float = 0.6) -> List[LogicalProposition]:
        """
        Extract logical propositions from Theia
        
        Args:
            events: List of event types
            metrics: List of on-chain metrics
            context: Optional context
            min_confidence: Minimum confidence threshold
            
        Returns:
            List of LogicalProposition objects
        """
        logger.info(f"Extracting logical propositions: {len(events)} events × {len(metrics)} metrics")
        
        # Get knowledge graph from Theia
        knowledge_graph = self.theia.extract_knowledge_graph(events, metrics, context)
        
        # Convert to propositions
        propositions = []
        for (event, metric), relationship in knowledge_graph['relationships'].items():
            if relationship['confidence'] >= min_confidence:
                prop = LogicalProposition(
                    antecedent=event,
                    consequent=metric,
                    operator=LogicOperator.IMPLIES,
                    direction=Direction(relationship['direction']),
                    monotonic=relationship.get('monotonic', False),
                    confidence=relationship['confidence'],
                    explanation=relationship.get('explanation', '')
                )
                propositions.append(prop)
        
        self.propositions = propositions
        logger.info(f"✅ Extracted {len(propositions)} logical propositions")
        
        return propositions
    
    def get_propositions_for_metric(self, metric: str) -> List[LogicalProposition]:
        """Get all propositions affecting a specific metric"""
        return [p for p in self.propositions if p.consequent == metric]
    
    def get_propositions_for_event(self, event: str) -> List[LogicalProposition]:
        """Get all propositions caused by a specific event"""
        return [p for p in self.propositions if p.antecedent == event]
    
    def build_causal_dag(self) -> Dict[str, List[str]]:
        """
        Build a causal DAG from propositions
        
        Returns:
            Dictionary mapping metrics -> list of events that affect them
        """
        dag = {}
        for prop in self.propositions:
            if prop.consequent not in dag:
                dag[prop.consequent] = []
            dag[prop.consequent].append(prop.antecedent)
        
        return dag
    
    def get_constraints_for_dml(self) -> Dict[str, Dict[str, Any]]:
        """
        Extract constraints for DML estimation
        
        Returns:
            Dictionary mapping (event, metric) -> constraint dict with:
            - sign: +1 or -1 (for sign constraint)
            - monotonic: bool (for monotonicity regularization)
            - confidence: float (weight for constraint)
        """
        constraints = {}
        for prop in self.propositions:
            key = (prop.antecedent, prop.consequent)
            constraints[key] = {
                'sign': 1 if prop.direction == Direction.POSITIVE else -1,
                'monotonic': prop.monotonic,
                'confidence': prop.confidence
            }
        
        return constraints
    
    def generate_logic_summary(self) -> str:
        """Generate human-readable summary of extracted logic"""
        if not self.propositions:
            return "No logical propositions extracted."
        
        summary = f"Extracted {len(self.propositions)} Logical Propositions:\n\n"
        
        # Group by consequent
        by_metric = {}
        for prop in self.propositions:
            if prop.consequent not in by_metric:
                by_metric[prop.consequent] = []
            by_metric[prop.consequent].append(prop)
        
        for metric, props in by_metric.items():
            summary += f"📊 {metric}:\n"
            for prop in props:
                direction_str = "↑" if prop.direction == Direction.POSITIVE else "↓"
                mono_str = " (monotonic)" if prop.monotonic else ""
                summary += f"  • {prop.antecedent} → {direction_str}{mono_str} (conf: {prop.confidence:.2f})\n"
            summary += "\n"
        
        return summary

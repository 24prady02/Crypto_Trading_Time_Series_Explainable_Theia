"""
Integrated Theia-D²ORA System
Complete integration of Theia knowledge, logic gates, constrained DML, and gated LSTM
"""

import logging
import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional, Any
import torch

from theia_integration import TheiaKnowledgeExtractor
from logic_extraction import LogicExtractor, LogicalProposition
from fuzzy_logic_gates import FuzzyLogicGateSystem
from constrained_dml import ConstrainedDML
from gated_lstm import GatedLSTMPredictor
from explainability_engine import ExplainabilityEngine

logger = logging.getLogger(__name__)

class IntegratedTheiaSystem:
    """
    Complete integrated system combining:
    1. Theia D²ORA knowledge extraction
    2. Logic extraction and propositional rules
    3. Constrained DML estimation
    4. Gated LSTM prediction
    5. Explainability engine
    """
    
    def __init__(self,
                 theia_model_name: str = "Chainbase-Labs/Theia-Llama-3.1-8B-v1",
                 device: str = "cpu",
                 load_theia: bool = True):
        """
        Initialize integrated system
        
        Args:
            theia_model_name: HuggingFace model identifier
            device: Device for computation
            load_theia: Whether to load Theia model (can skip for testing)
        """
        self.device = device
        
        # Initialize Theia
        if load_theia:
            logger.info("Loading Theia model...")
            self.theia = TheiaKnowledgeExtractor(
                model_name=theia_model_name,
                device=device,
                load_in_8bit=True
            )
            
            # Verify model is actually loaded
            if self.theia.model is not None:
                logger.info(f"✅ Theia model LOADED successfully: {theia_model_name}")
                logger.info(f"   Device: {device}, Model type: {type(self.theia.model).__name__}")
            else:
                logger.warning("⚠️ Theia model loading FAILED - will use mock responses")
        else:
            self.theia = None
            logger.info("Skipping Theia model loading (testing mode)")
        
        # Initialize components
        self.logic_extractor = LogicExtractor(self.theia) if self.theia else None
        self.constrained_dml = ConstrainedDML()
        self.gate_system = None
        self.gated_lstm = None
        self.explainability_engine = None
        
        # Storage
        self.propositions = []
        self.dml_results = {}
        self.knowledge_graph = None
    
    def extract_knowledge(self,
                         events: List[str],
                         metrics: List[str],
                         context: Optional[str] = None,
                         min_confidence: float = 0.6) -> Dict[str, Any]:
        """
        Step 1: Extract knowledge from Theia
        
        Args:
            events: List of event types
            metrics: List of on-chain metrics
            context: Optional context
            min_confidence: Minimum confidence threshold
        
        Returns:
            Knowledge graph dictionary
        """
        logger.info("=" * 80)
        logger.info("STEP 1: EXTRACTING KNOWLEDGE FROM THEIA")
        logger.info("=" * 80)
        
        if self.logic_extractor is None:
            logger.warning("Theia not loaded, using mock knowledge")
            # Create mock propositions for testing
            self.propositions = self._create_mock_propositions(events, metrics)
        else:
            # Extract propositions
            self.propositions = self.logic_extractor.extract_propositions(
                events, metrics, context, min_confidence
            )
        
        # Build knowledge graph
        self.knowledge_graph = {
            'events': events,
            'metrics': metrics,
            'propositions': self.propositions,
            'summary': self.logic_extractor.generate_logic_summary() if self.logic_extractor else "Mock mode"
        }
        
        logger.info(f"✅ Extracted {len(self.propositions)} logical propositions")
        
        return self.knowledge_graph
    
    def estimate_causal_effects(self,
                                df: pd.DataFrame,
                                features: List[str],
                                events: List[str],
                                metrics: List[str]) -> Dict:
        """
        Step 2: Estimate causal effects with constraints
        
        Args:
            df: DataFrame with data
            features: List of feature variables
            events: List of event variables (treatments)
            metrics: List of metric variables (outcomes)
        
        Returns:
            Dictionary of DML results
        """
        logger.info("=" * 80)
        logger.info("STEP 2: ESTIMATING CAUSAL EFFECTS WITH CONSTRAINTS")
        logger.info("=" * 80)
        
        # Get constraints from propositions
        constraints = self.logic_extractor.get_constraints_for_dml() if self.logic_extractor else {}
        
        # Estimate with constraints
        self.dml_results = self.constrained_dml.estimate_batch_with_constraints(
            df=df,
            treatments=events,
            outcomes=metrics,
            features=features,
            all_constraints=constraints
        )
        
        logger.info(f"✅ Estimated {len(self.dml_results)} causal effects")
        
        return self.dml_results
    
    def build_gated_lstm(self,
                        input_size: int,
                        hidden_size: int = 64,
                        num_layers: int = 2,
                        output_size: int = 1) -> GatedLSTMPredictor:
        """
        Step 3: Build gated LSTM with logic gates
        
        Args:
            input_size: Input feature dimension
            hidden_size: Hidden state dimension
            num_layers: Number of LSTM layers
            output_size: Output dimension
        
        Returns:
            GatedLSTMPredictor instance
        """
        logger.info("=" * 80)
        logger.info("STEP 3: BUILDING GATED LSTM")
        logger.info("=" * 80)
        
        # Build gate system
        if self.propositions:
            self.gate_system = FuzzyLogicGateSystem(self.propositions)
            logger.info(f"✅ Built gate system with {len(self.gate_system.gates)} metric gates")
        else:
            self.gate_system = None
            logger.warning("No propositions available, building LSTM without gates")
        
        # Build gated LSTM
        self.gated_lstm = GatedLSTMPredictor(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            output_size=output_size,
            gate_system=self.gate_system,
            device=self.device
        )
        
        logger.info("✅ Gated LSTM built successfully")
        
        return self.gated_lstm
    
    def train_predictor(self,
                       X: np.ndarray,
                       y: np.ndarray,
                       event_inputs: Optional[Dict[str, np.ndarray]] = None,
                       epochs: int = 50,
                       batch_size: int = 32,
                       learning_rate: float = 0.001):
        """
        Step 4: Train the gated LSTM predictor
        
        Args:
            X: Input sequences [n_samples, seq_len, n_features]
            y: Target values [n_samples, output_size]
            event_inputs: Dictionary of event sequences
            epochs: Number of training epochs
            batch_size: Batch size
            learning_rate: Learning rate
        """
        logger.info("=" * 80)
        logger.info("STEP 4: TRAINING GATED LSTM")
        logger.info("=" * 80)
        
        if self.gated_lstm is None:
            raise ValueError("Must build gated LSTM first")
        
        self.gated_lstm.train(
            X=X,
            y=y,
            event_inputs=event_inputs,
            epochs=epochs,
            batch_size=batch_size,
            learning_rate=learning_rate
        )
        
        logger.info("✅ Training complete")
    
    def predict_with_explanation(self,
                                X: np.ndarray,
                                event_inputs: Dict[str, float],
                                target_metrics: List[str],
                                top_k: int = 5) -> Dict[str, Any]:
        """
        Step 5: Make predictions with full explanations
        
        Args:
            X: Input sequences [n_samples, seq_len, n_features]
            event_inputs: Dictionary of event magnitudes
            target_metrics: List of target metrics
            top_k: Number of top factors to include
        
        Returns:
            Dictionary with predictions and explanations
        """
        logger.info("=" * 80)
        logger.info("STEP 5: PREDICTING WITH EXPLANATIONS")
        logger.info("=" * 80)
        
        if self.gated_lstm is None:
            raise ValueError("Must build and train gated LSTM first")
        
        # Make predictions
        # Convert event_inputs to sequences if needed
        event_sequences = self._prepare_event_inputs(X, event_inputs)
        
        predictions = self.gated_lstm.predict(X, event_sequences)
        
        # Get gate activations (simplified - in practice, extract from model)
        gate_activations = self._compute_gate_activations(event_inputs)
        
        # Build explainability engine
        self.explainability_engine = ExplainabilityEngine(
            propositions=self.propositions,
            dml_results=self.dml_results,
            gate_activations=gate_activations
        )
        
        # Generate explanations
        explanations = {}
        for i, metric in enumerate(target_metrics):
            pred_value = predictions[0, i] if predictions.ndim > 1 else predictions[0]
            explanations[metric] = self.explainability_engine.explain_prediction(
                prediction=pred_value,
                target_metric=metric,
                event_inputs=event_inputs,
                top_k=top_k
            )
        
        logger.info("✅ Predictions and explanations generated")
        
        return {
            'predictions': predictions,
            'explanations': explanations,
            'full_report': self.explainability_engine.generate_report(
                {m: predictions[0, i] if predictions.ndim > 1 else predictions[0]
                 for i, m in enumerate(target_metrics)},
                event_inputs,
                top_k
            )
        }
    
    def _create_mock_propositions(self, events: List[str], metrics: List[str]) -> List:
        """Create mock propositions for testing"""
        from logic_extraction import LogicalProposition, LogicOperator, Direction
        
        mock_props = []
        # Create some mock relationships
        mock_relationships = [
            (events[0] if events else "FedRateHike", metrics[0] if metrics else "ExchangeOutflow", "positive", True),
            (events[1] if len(events) > 1 else "BitcoinHalving", metrics[1] if len(metrics) > 1 else "HashRate", "positive", True),
        ]
        
        for event, metric, direction, monotonic in mock_relationships:
            prop = LogicalProposition(
                antecedent=event,
                consequent=metric,
                operator=LogicOperator.IMPLIES,
                direction=Direction(direction),
                monotonic=monotonic,
                confidence=0.8,
                explanation=f"Mock: {event} → {metric}"
            )
            mock_props.append(prop)
        
        return mock_props
    
    def _prepare_event_inputs(self,
                              X: np.ndarray,
                              event_inputs: Dict[str, float]) -> Dict[str, np.ndarray]:
        """Prepare event inputs as sequences"""
        n_samples, seq_len, _ = X.shape
        event_sequences = {}
        
        for event, magnitude in event_inputs.items():
            # Create sequence with constant magnitude
            event_sequences[event] = np.full((n_samples, seq_len), magnitude)
        
        return event_sequences
    
    def _compute_gate_activations(self,
                                  event_inputs: Dict[str, float]) -> Dict[Tuple[str, str], float]:
        """Compute gate activations from event inputs"""
        activations = {}
        
        for prop in self.propositions:
            event = prop.antecedent
            metric = prop.consequent
            if event in event_inputs:
                # Simple activation: normalize event magnitude
                magnitude = event_inputs[event]
                activation = min(1.0, abs(magnitude) / 10.0)  # Normalize to [0, 1]
                activations[(event, metric)] = activation
        
        return activations
    
    def run_complete_pipeline(self,
                             df: pd.DataFrame,
                             events: List[str],
                             metrics: List[str],
                             features: List[str],
                             X_train: np.ndarray,
                             y_train: np.ndarray,
                             X_test: np.ndarray,
                             event_inputs: Dict[str, float],
                             context: Optional[str] = None) -> Dict[str, Any]:
        """
        Run complete integrated pipeline
        
        Args:
            df: DataFrame with data
            events: List of event types
            metrics: List of on-chain metrics
            features: List of feature variables
            X_train: Training sequences
            y_train: Training targets
            X_test: Test sequences
            event_inputs: Event magnitudes for prediction
            context: Optional context for Theia
        
        Returns:
            Complete results dictionary
        """
        logger.info("=" * 80)
        logger.info("RUNNING COMPLETE INTEGRATED THEIA-D²ORA PIPELINE")
        logger.info("=" * 80)
        
        # Step 1: Extract knowledge
        knowledge_graph = self.extract_knowledge(events, metrics, context)
        
        # Step 2: Estimate causal effects
        dml_results = self.estimate_causal_effects(df, features, events, metrics)
        
        # Step 3: Build gated LSTM
        input_size = X_train.shape[2]
        output_size = y_train.shape[1] if y_train.ndim > 1 else 1
        self.build_gated_lstm(input_size, output_size=output_size)
        
        # Step 4: Train
        self.train_predictor(X_train, y_train, epochs=50)
        
        # Step 5: Predict with explanations
        results = self.predict_with_explanation(X_test, event_inputs, metrics)
        
        return {
            'knowledge_graph': knowledge_graph,
            'dml_results': dml_results,
            'predictions': results['predictions'],
            'explanations': results['explanations'],
            'full_report': results['full_report']
        }

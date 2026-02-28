"""
Fuzzy Logic Gates Module
Implements differentiable fuzzy logic gates for neuro-symbolic integration
"""

import torch
import torch.nn as nn
import numpy as np
from typing import Dict, List, Tuple, Optional, Callable
import logging

logger = logging.getLogger(__name__)

class FuzzyAND(nn.Module):
    """
    Fuzzy AND gate
    
    Implements: out = a * b (product) or min(a, b)
    """
    
    def __init__(self, method: str = "product"):
        """
        Args:
            method: "product" or "min"
        """
        super(FuzzyAND, self).__init__()
        self.method = method
    
    def forward(self, a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
        """
        Args:
            a: First input tensor
            b: Second input tensor
            
        Returns:
            Fuzzy AND output
        """
        if self.method == "product":
            return a * b
        else:  # min
            return torch.min(a, b)

class FuzzyOR(nn.Module):
    """
    Fuzzy OR gate
    
    Implements: out = a + b - a*b (probabilistic sum) or max(a, b)
    """
    
    def __init__(self, method: str = "probabilistic"):
        """
        Args:
            method: "probabilistic" or "max"
        """
        super(FuzzyOR, self).__init__()
        self.method = method
    
    def forward(self, a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
        """
        Args:
            a: First input tensor
            b: Second input tensor
            
        Returns:
            Fuzzy OR output
        """
        if self.method == "probabilistic":
            return a + b - a * b
        else:  # max
            return torch.max(a, b)

class FuzzyImplication(nn.Module):
    """
    Fuzzy Implication gate (→)
    
    Represents: if antecedent is high, consequent is allowed;
                if antecedent is low, consequent is suppressed.
    
    Implementation: G = σ(W * [antecedent; state] + b)
    or fixed: G = min(1, antecedent / threshold)
    """
    
    def __init__(self,
                 input_dim: int,
                 trainable: bool = True,
                 threshold: float = 0.5):
        """
        Args:
            input_dim: Dimension of input (antecedent + state)
            trainable: Whether gate parameters are trainable
            threshold: Threshold for fixed gate (if not trainable)
        """
        super(FuzzyImplication, self).__init__()
        self.trainable = trainable
        self.threshold = threshold
        
        if trainable:
            self.gate_net = nn.Sequential(
                nn.Linear(input_dim, 32),
                nn.ReLU(),
                nn.Linear(32, 1),
                nn.Sigmoid()
            )
        else:
            self.gate_net = None
    
    def forward(self,
                antecedent: torch.Tensor,
                state: Optional[torch.Tensor] = None) -> torch.Tensor:
        """
        Args:
            antecedent: Event magnitude or input signal [batch, ...]
            state: Optional state vector [batch, state_dim]
            
        Returns:
            Gate activation value [0, 1]
        """
        if self.trainable and self.gate_net is not None:
            # Flatten antecedent if needed
            if antecedent.dim() > 1:
                antecedent_flat = antecedent.view(antecedent.size(0), -1)
            else:
                antecedent_flat = antecedent.unsqueeze(1)
            
            # Concatenate with state if provided
            if state is not None:
                if state.dim() > 1:
                    state_flat = state.view(state.size(0), -1)
                else:
                    state_flat = state.unsqueeze(1)
                combined = torch.cat([antecedent_flat, state_flat], dim=1)
            else:
                combined = antecedent_flat
            
            # Ensure input dimension matches
            if combined.size(1) != self.gate_net[0].in_features:
                # Adjust if needed
                combined = combined[:, :self.gate_net[0].in_features]
            
            return self.gate_net(combined).squeeze(-1)
        else:
            # Fixed gate: min(1, antecedent / threshold)
            return torch.clamp(antecedent / self.threshold, 0.0, 1.0)

class CausalGateLayer(nn.Module):
    """
    Layer of causal gates for a specific metric
    
    Implements residual gating: 
    h_new = (1 - G) * h_old + G * update
    """
    
    def __init__(self,
                 hidden_dim: int,
                 num_gates: int,
                 gate_input_dim: Optional[int] = None):
        """
        Args:
            hidden_dim: Dimension of hidden state
            num_gates: Number of causal gates
            gate_input_dim: Input dimension for gates (default: hidden_dim)
        """
        super(CausalGateLayer, self).__init__()
        self.hidden_dim = hidden_dim
        self.num_gates = num_gates
        self.gate_input_dim = gate_input_dim or hidden_dim
        
        # Create gates
        self.gates = nn.ModuleList([
            FuzzyImplication(self.gate_input_dim, trainable=True)
            for _ in range(num_gates)
        ])
        
        # Update network
        self.update_net = nn.Sequential(
            nn.Linear(self.gate_input_dim, hidden_dim),
            nn.Tanh()
        )
    
    def forward(self,
                hidden_state: torch.Tensor,
                event_inputs: List[torch.Tensor],
                previous_state: Optional[torch.Tensor] = None) -> torch.Tensor:
        """
        Args:
            hidden_state: Current hidden state [batch, hidden_dim]
            event_inputs: List of event magnitudes [batch, ...] for each gate
            previous_state: Previous hidden state (for residual connection)
            
        Returns:
            Updated hidden state
        """
        batch_size = hidden_state.size(0)
        
        # Initialize with current state if no previous state
        if previous_state is None:
            previous_state = hidden_state
        
        # Compute gate activations
        gate_outputs = []
        for i, (gate, event_input) in enumerate(zip(self.gates, event_inputs)):
            # Ensure event_input is properly shaped
            if event_input.dim() == 1:
                event_input = event_input.unsqueeze(1)
            
            # Compute gate activation
            gate_activation = gate(event_input, hidden_state)
            gate_outputs.append(gate_activation)
        
        # Combine gate outputs (average for multiple gates)
        if len(gate_outputs) > 0:
            combined_gate = torch.stack(gate_outputs, dim=1).mean(dim=1)
        else:
            combined_gate = torch.zeros(batch_size, device=hidden_state.device)
        
        # Compute update
        # Concatenate all event inputs
        if event_inputs:
            event_concat = torch.cat([e.view(batch_size, -1) for e in event_inputs], dim=1)
            # Pad or truncate to match gate_input_dim
            if event_concat.size(1) < self.gate_input_dim:
                padding = torch.zeros(batch_size, self.gate_input_dim - event_concat.size(1),
                                   device=event_concat.device)
                event_concat = torch.cat([event_concat, padding], dim=1)
            elif event_concat.size(1) > self.gate_input_dim:
                event_concat = event_concat[:, :self.gate_input_dim]
            
            update = self.update_net(event_concat)
        else:
            update = torch.zeros_like(hidden_state)
        
        # Residual gating: h_new = (1 - G) * h_old + G * update
        combined_gate = combined_gate.unsqueeze(-1)  # [batch, 1]
        new_state = (1 - combined_gate) * previous_state + combined_gate * update
        
        return new_state

class FuzzyLogicGateSystem:
    """
    Complete fuzzy logic gate system for managing causal relationships
    """
    
    def __init__(self, propositions: List):
        """
        Args:
            propositions: List of LogicalProposition objects
        """
        self.propositions = propositions
        self.gates = {}
        self._build_gates()
    
    def _build_gates(self):
        """Build gates for each metric based on propositions"""
        from logic_extraction import LogicalProposition
        
        # Group propositions by consequent (metric)
        by_metric = {}
        for prop in self.propositions:
            if prop.consequent not in by_metric:
                by_metric[prop.consequent] = []
            by_metric[prop.consequent].append(prop)
        
        # Create gate layer for each metric
        for metric, props in by_metric.items():
            self.gates[metric] = CausalGateLayer(
                hidden_dim=64,  # Default, can be configured
                num_gates=len(props),
                gate_input_dim=32
            )
    
    def get_gate_for_metric(self, metric: str):
        """Get gate layer for a specific metric"""
        return self.gates.get(metric, None)
    
    def apply_gates(self,
                   metric: str,
                   hidden_state: torch.Tensor,
                   event_inputs: Dict[str, torch.Tensor],
                   previous_state: Optional[torch.Tensor] = None) -> torch.Tensor:
        """
        Apply gates for a specific metric
        
        Args:
            metric: Target metric name
            hidden_state: Current hidden state
            event_inputs: Dictionary mapping event names -> input tensors
            previous_state: Previous hidden state
            
        Returns:
            Updated hidden state
        """
        gate = self.get_gate_for_metric(metric)
        if gate is None:
            return hidden_state
        
        # Get relevant event inputs for this metric
        relevant_events = [p.antecedent for p in self.propositions if p.consequent == metric]
        event_tensors = [event_inputs.get(e, torch.zeros_like(hidden_state[:, 0])) for e in relevant_events]
        
        return gate(hidden_state, event_tensors, previous_state)

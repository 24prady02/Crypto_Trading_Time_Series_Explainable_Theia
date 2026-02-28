"""
Gated LSTM Module
LSTM architecture with embedded fuzzy logic gates for causal structure
"""

import torch
import torch.nn as nn
import numpy as np
from typing import Dict, List, Tuple, Optional, Any
import logging

from fuzzy_logic_gates import FuzzyLogicGateSystem, CausalGateLayer

logger = logging.getLogger(__name__)

class GatedLSTMCell(nn.Module):
    """
    LSTM cell with causal gates
    
    Integrates fuzzy logic gates into LSTM cell updates
    """
    
    def __init__(self,
                 input_size: int,
                 hidden_size: int,
                 gate_system: Optional[FuzzyLogicGateSystem] = None):
        """
        Args:
            input_size: Input feature dimension
            hidden_size: Hidden state dimension
            gate_system: FuzzyLogicGateSystem for causal gating
        """
        super(GatedLSTMCell, self).__init__()
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.gate_system = gate_system
        
        # Standard LSTM gates
        self.lstm_cell = nn.LSTMCell(input_size, hidden_size)
        
        # Causal gate layers (one per metric/feature)
        self.causal_gates = nn.ModuleDict()
    
    def forward(self,
                input_t: torch.Tensor,
                hidden: Optional[Tuple[torch.Tensor, torch.Tensor]] = None,
                event_inputs: Optional[Dict[str, torch.Tensor]] = None) -> Tuple[torch.Tensor, torch.Tensor]:
        """
        Forward pass with causal gating
        
        Args:
            input_t: Input at time t [batch, input_size]
            hidden: (h_t, c_t) tuple from previous step
            event_inputs: Dictionary of event magnitudes
        
        Returns:
            (h_t+1, c_t+1) tuple
        """
        batch_size = input_t.size(0)
        
        # Initialize hidden state if needed
        if hidden is None:
            h_t = torch.zeros(batch_size, self.hidden_size, device=input_t.device)
            c_t = torch.zeros(batch_size, self.hidden_size, device=input_t.device)
        else:
            h_t, c_t = hidden
        
        # Standard LSTM update
        h_new, c_new = self.lstm_cell(input_t, (h_t, c_t))
        
        # Apply causal gates if available
        if self.gate_system is not None and event_inputs is not None:
            # Apply gates to relevant parts of hidden state
            # For simplicity, we apply gates to the entire hidden state
            # In practice, you might want to apply different gates to different feature groups
            
            # Get gate activations for all metrics
            gate_activations = []
            for metric in self.gate_system.gates.keys():
                gate = self.gate_system.get_gate_for_metric(metric)
                if gate is not None:
                    # Apply gate
                    h_gated = self.gate_system.apply_gates(
                        metric, h_new, event_inputs, h_t
                    )
                    gate_activations.append(h_gated)
            
            # Combine gate outputs (average if multiple)
            if gate_activations:
                h_gated_combined = torch.stack(gate_activations).mean(dim=0)
                # Blend with original: h_final = α * h_gated + (1-α) * h_new
                alpha = 0.3  # Gate influence weight
                h_new = alpha * h_gated_combined + (1 - alpha) * h_new
        
        return h_new, c_new

class GatedLSTM(nn.Module):
    """
    Multi-layer LSTM with causal gates
    
    Architecture:
    - Input Layer
    - LSTM Layer 1 (with gates)
    - Dropout
    - LSTM Layer 2 (with gates)
    - Dropout
    - Output Layer
    """
    
    def __init__(self,
                 input_size: int,
                 hidden_size: int = 64,
                 num_layers: int = 2,
                 output_size: int = 1,
                 dropout: float = 0.2,
                 gate_system: Optional[FuzzyLogicGateSystem] = None):
        """
        Args:
            input_size: Input feature dimension
            hidden_size: Hidden state dimension
            num_layers: Number of LSTM layers
            output_size: Output dimension
            dropout: Dropout rate
            gate_system: FuzzyLogicGateSystem for causal gating
        """
        super(GatedLSTM, self).__init__()
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.output_size = output_size
        self.gate_system = gate_system
        
        # LSTM layers
        self.lstm_layers = nn.ModuleList()
        for i in range(num_layers):
            if i == 0:
                self.lstm_layers.append(
                    GatedLSTMCell(input_size, hidden_size, gate_system)
                )
            else:
                self.lstm_layers.append(
                    GatedLSTMCell(hidden_size, hidden_size, gate_system)
                )
        
        self.dropout = nn.Dropout(dropout)
        
        # Output layers
        self.fc1 = nn.Linear(hidden_size, hidden_size // 2)
        self.fc2 = nn.Linear(hidden_size // 2, output_size)
        self.relu = nn.ReLU()
    
    def forward(self,
                x: torch.Tensor,
                event_inputs: Optional[Dict[str, torch.Tensor]] = None) -> torch.Tensor:
        """
        Forward pass
        
        Args:
            x: Input sequence [batch, seq_len, input_size]
            event_inputs: Dictionary of event magnitudes [batch, seq_len, ...]
        
        Returns:
            Output predictions [batch, output_size]
        """
        batch_size, seq_len, _ = x.size()
        
        # Initialize hidden states
        hiddens = [None] * self.num_layers
        
        # Process sequence
        for t in range(seq_len):
            x_t = x[:, t, :]  # [batch, input_size]
            
            # Extract event inputs for this timestep if available
            event_t = None
            if event_inputs is not None:
                event_t = {k: v[:, t] if v.dim() > 1 else v for k, v in event_inputs.items()}
            
            # Pass through each LSTM layer
            for i, lstm_layer in enumerate(self.lstm_layers):
                hiddens[i] = lstm_layer(x_t, hiddens[i], event_t)
                x_t = hiddens[i][0]  # Use hidden state as input to next layer
                if i < len(self.lstm_layers) - 1:
                    x_t = self.dropout(x_t)
        
        # Final hidden state from last layer
        final_hidden = hiddens[-1][0]  # [batch, hidden_size]
        
        # Output layers
        out = self.relu(self.fc1(final_hidden))
        out = self.dropout(out)
        out = self.fc2(out)
        
        return out

class GatedLSTMPredictor:
    """
    Complete gated LSTM prediction system
    """
    
    def __init__(self,
                 input_size: int,
                 hidden_size: int = 64,
                 num_layers: int = 2,
                 output_size: int = 1,
                 dropout: float = 0.2,
                 gate_system: Optional[FuzzyLogicGateSystem] = None,
                 device: str = "cpu"):
        """
        Initialize gated LSTM predictor
        
        Args:
            input_size: Input feature dimension
            hidden_size: Hidden state dimension
            num_layers: Number of LSTM layers
            output_size: Output dimension
            dropout: Dropout rate
            gate_system: FuzzyLogicGateSystem
            device: Device to run on
        """
        self.device = device
        self.model = GatedLSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            output_size=output_size,
            dropout=dropout,
            gate_system=gate_system
        ).to(device)
        
        self.gate_system = gate_system
    
    def train(self,
              X: np.ndarray,
              y: np.ndarray,
              event_inputs: Optional[Dict[str, np.ndarray]] = None,
              epochs: int = 50,
              batch_size: int = 32,
              learning_rate: float = 0.001,
              validation_split: float = 0.2):
        """
        Train the gated LSTM
        
        Args:
            X: Input sequences [n_samples, seq_len, n_features]
            y: Target values [n_samples, output_size]
            event_inputs: Dictionary of event sequences
            epochs: Number of training epochs
            batch_size: Batch size
            learning_rate: Learning rate
            validation_split: Validation split ratio
        """
        import torch.optim as optim
        from torch.utils.data import DataLoader, TensorDataset
        
        # Convert to tensors
        X_tensor = torch.FloatTensor(X).to(self.device)
        y_tensor = torch.FloatTensor(y).to(self.device)
        
        # Convert event inputs to tensors
        event_tensors = None
        if event_inputs is not None:
            event_tensors = {k: torch.FloatTensor(v).to(self.device) for k, v in event_inputs.items()}
        
        # Split data
        n_train = int(len(X) * (1 - validation_split))
        X_train, X_val = X_tensor[:n_train], X_tensor[n_train:]
        y_train, y_val = y_tensor[:n_train], y_tensor[n_train:]
        
        if event_tensors is not None:
            event_train = {k: v[:n_train] for k, v in event_tensors.items()}
            event_val = {k: v[n_train:] for k, v in event_tensors.items()}
        else:
            event_train = event_val = None
        
        # Data loaders
        train_dataset = TensorDataset(X_train, y_train)
        train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
        
        # Optimizer and loss
        optimizer = optim.Adam(self.model.parameters(), lr=learning_rate)
        criterion = nn.MSELoss()
        
        # Training loop
        self.model.train()
        for epoch in range(epochs):
            total_loss = 0.0
            for batch_X, batch_y in train_loader:
                optimizer.zero_grad()
                
                # Prepare event inputs for batch
                batch_events = None
                if event_train is not None:
                    batch_events = {k: v for k, v in event_train.items()}
                
                # Forward pass
                outputs = self.model(batch_X, batch_events)
                loss = criterion(outputs, batch_y)
                
                # Backward pass
                loss.backward()
                optimizer.step()
                
                total_loss += loss.item()
            
            avg_loss = total_loss / len(train_loader)
            
            # Validation
            if event_val is not None:
                self.model.eval()
                with torch.no_grad():
                    val_outputs = self.model(X_val, event_val)
                    val_loss = criterion(val_outputs, y_val).item()
                self.model.train()
                
                if epoch % 10 == 0:
                    logger.info(f"Epoch {epoch}: Train Loss = {avg_loss:.4f}, Val Loss = {val_loss:.4f}")
            else:
                if epoch % 10 == 0:
                    logger.info(f"Epoch {epoch}: Train Loss = {avg_loss:.4f}")
    
    def predict(self,
                X: np.ndarray,
                event_inputs: Optional[Dict[str, np.ndarray]] = None) -> np.ndarray:
        """
        Make predictions
        
        Args:
            X: Input sequences [n_samples, seq_len, n_features]
            event_inputs: Dictionary of event sequences
        
        Returns:
            Predictions [n_samples, output_size]
        """
        self.model.eval()
        
        X_tensor = torch.FloatTensor(X).to(self.device)
        event_tensors = None
        if event_inputs is not None:
            event_tensors = {k: torch.FloatTensor(v).to(self.device) for k, v in event_inputs.items()}
        
        with torch.no_grad():
            predictions = self.model(X_tensor, event_tensors)
        
        return predictions.cpu().numpy()

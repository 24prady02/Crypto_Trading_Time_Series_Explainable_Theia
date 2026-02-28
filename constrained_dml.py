"""
Constrained Double Machine Learning Module
DML estimation with logic-based constraints (sign, monotonicity)
"""

import pandas as pd
import numpy as np
import logging
from typing import Dict, List, Tuple, Optional, Any
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold
from scipy.optimize import minimize
import warnings
warnings.filterwarnings('ignore')

logger = logging.getLogger(__name__)

class ConstrainedDML:
    """
    Double Machine Learning with logic-based constraints
    
    Constraints:
    - Sign constraints: θ must have correct sign (positive/negative)
    - Monotonicity: Effect must be monotonic (larger event → larger effect)
    """
    
    def __init__(self,
                 n_splits: int = 5,
                 constraint_weight: float = 1.0,
                 monotonicity_weight: float = 0.5):
        """
        Args:
            n_splits: Number of cross-validation folds
            constraint_weight: Weight for constraint violations
            monotonicity_weight: Weight for monotonicity regularization
        """
        self.n_splits = n_splits
        self.constraint_weight = constraint_weight
        self.monotonicity_weight = monotonicity_weight
    
    def estimate_with_constraints(self,
                                  df: pd.DataFrame,
                                  treatment: str,
                                  outcome: str,
                                  features: List[str],
                                  constraints: Optional[Dict[str, Any]] = None) -> Tuple[float, Tuple, Dict]:
        """
        Estimate causal effect with constraints
        
        Args:
            df: DataFrame with data
            treatment: Treatment variable name
            outcome: Outcome variable name
            constraints: Dictionary with:
                - sign: +1 or -1 (required sign)
                - monotonic: bool (monotonicity requirement)
                - confidence: float (weight for constraint)
        
        Returns:
            (effect, (lower_ci, upper_ci), metrics_dict)
        """
        # Clean data
        required_cols = features + [treatment, outcome]
        df_clean = df[required_cols].copy().dropna()
        
        if len(df_clean) < 50:
            return 0.0, (0.0, 0.0), {'mse': 0.0, 'r2': 0.0, 'constraint_violation': 0.0}
        
        # Standard DML estimation
        effects = []
        performances = []
        constraint_violations = []
        
        kf = KFold(n_splits=min(self.n_splits, len(df_clean) // 20), shuffle=True, random_state=42)
        
        for train_idx, test_idx in kf.split(df_clean):
            df_train = df_clean.iloc[train_idx]
            df_test = df_clean.iloc[test_idx]
            
            # Train nuisance functions
            X_train = df_train[features].values
            T_train = df_train[treatment].values
            Y_train = df_train[outcome].values
            
            # Model for E[T|X]
            model_t = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
            model_t.fit(X_train, T_train)
            T_pred = model_t.predict(df_test[features].values)
            
            # Model for E[Y|X]
            model_y = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
            model_y.fit(X_train, Y_train)
            Y_pred = model_y.predict(df_test[features].values)
            
            # Compute residuals
            T_residual = df_test[treatment].values - T_pred
            Y_residual = df_test[outcome].values - Y_pred
            
            # Estimate causal effect (simple linear regression on residuals)
            if np.var(T_residual) > 1e-10:
                theta = np.cov(Y_residual, T_residual)[0, 1] / np.var(T_residual)
            else:
                theta = 0.0
            
            # Apply constraints
            if constraints is not None:
                theta = self._apply_constraints(theta, T_residual, Y_residual, constraints)
                violation = self._compute_constraint_violation(theta, constraints)
                constraint_violations.append(violation)
            
            effects.append(theta)
            
            # Performance metrics
            Y_pred_full = Y_pred + theta * T_residual
            mse = np.mean((df_test[outcome].values - Y_pred_full) ** 2)
            r2 = 1 - mse / np.var(df_test[outcome].values)
            performances.append({'mse': mse, 'r2': r2})
        
        # Aggregate results
        effect = np.mean(effects)
        effect_std = np.std(effects)
        ci_lower = effect - 1.96 * effect_std
        ci_upper = effect + 1.96 * effect_std
        
        avg_performance = {
            'mse': np.mean([p['mse'] for p in performances]),
            'r2': np.mean([p['r2'] for p in performances])
        }
        
        if constraint_violations:
            avg_performance['constraint_violation'] = np.mean(constraint_violations)
        
        return effect, (ci_lower, ci_upper), avg_performance
    
    def _apply_constraints(self,
                          theta: float,
                          T_residual: np.ndarray,
                          Y_residual: np.ndarray,
                          constraints: Dict[str, Any]) -> float:
        """
        Apply constraints to theta estimate
        
        Uses constrained optimization to find theta that:
        1. Minimizes prediction error
        2. Satisfies sign constraint
        3. Satisfies monotonicity (if required)
        """
        sign_constraint = constraints.get('sign')
        monotonic = constraints.get('monotonic', False)
        confidence = constraints.get('confidence', 1.0)
        
        # If no constraints, return original estimate
        if sign_constraint is None and not monotonic:
            return theta
        
        # Objective function: minimize prediction error
        def objective(theta_val):
            Y_pred = Y_residual - theta_val * T_residual
            mse = np.mean((Y_residual - Y_pred) ** 2)
            return mse
        
        # Constraint: sign must match
        if sign_constraint is not None:
            if sign_constraint > 0 and theta < 0:
                # Force positive
                theta = max(0.0, theta)
            elif sign_constraint < 0 and theta > 0:
                # Force negative
                theta = min(0.0, theta)
        
        # Monotonicity constraint (simplified: ensure positive correlation)
        if monotonic:
            correlation = np.corrcoef(T_residual, Y_residual)[0, 1]
            if sign_constraint is not None:
                expected_corr = 1.0 if sign_constraint > 0 else -1.0
                if np.sign(correlation) != np.sign(expected_corr):
                    # Adjust theta to enforce monotonicity
                    theta = abs(theta) * np.sign(sign_constraint) if sign_constraint is not None else theta
        
        return theta
    
    def _compute_constraint_violation(self,
                                     theta: float,
                                     constraints: Dict[str, Any]) -> float:
        """Compute constraint violation score"""
        violation = 0.0
        
        sign_constraint = constraints.get('sign')
        if sign_constraint is not None:
            if sign_constraint > 0 and theta < 0:
                violation += abs(theta)
            elif sign_constraint < 0 and theta > 0:
                violation += abs(theta)
        
        return violation
    
    def estimate_batch_with_constraints(self,
                                       df: pd.DataFrame,
                                       treatments: List[str],
                                       outcomes: List[str],
                                       features: List[str],
                                       all_constraints: Dict[Tuple[str, str], Dict[str, Any]]) -> Dict:
        """
        Estimate multiple causal effects with constraints
        
        Args:
            df: DataFrame with data
            treatments: List of treatment variables
            outcomes: List of outcome variables
            features: List of feature variables
            all_constraints: Dictionary mapping (treatment, outcome) -> constraints
        
        Returns:
            Dictionary of results
        """
        results = {}
        
        for treatment in treatments:
            for outcome in outcomes:
                key = (treatment, outcome)
                constraints = all_constraints.get(key)
                
                try:
                    effect, ci, metrics = self.estimate_with_constraints(
                        df, treatment, outcome, features, constraints
                    )
                    
                    results[key] = {
                        'effect': effect,
                        'ci_lower': ci[0],
                        'ci_upper': ci[1],
                        'metrics': metrics,
                        'constraints_applied': constraints is not None
                    }
                except Exception as e:
                    logger.warning(f"Failed to estimate {treatment} -> {outcome}: {e}")
                    results[key] = {
                        'effect': 0.0,
                        'ci_lower': 0.0,
                        'ci_upper': 0.0,
                        'metrics': {'mse': 0.0, 'r2': 0.0},
                        'constraints_applied': False,
                        'error': str(e)
                    }
        
        return results

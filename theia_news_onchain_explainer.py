"""
Theia News/Event → On-Chain Metrics Explainer
Uses Theia's knowledge to explain how news and events affect on-chain metrics
"""

import logging
from typing import Dict, List, Any, Optional
from datetime import datetime
import pandas as pd

logger = logging.getLogger(__name__)


class TheiaNewsOnchainExplainer:
    """
    Explains how news/events affect on-chain metrics using Theia's knowledge
    
    This class:
    1. Detects news/events from market data
    2. Uses Theia to explain how events affect on-chain metrics
    3. Provides causal chains: News → On-chain Metric → Price Impact
    """
    
    def __init__(self, theia_system: Any = None):
        """
        Args:
            theia_system: IntegratedTheiaSystem instance
        """
        self.theia_system = theia_system
        self.theia = theia_system.theia if theia_system else None
    
    def detect_events_from_data(self, 
                                data: pd.DataFrame,
                                symbol: str) -> Dict[str, float]:
        """
        Detect news/events from market data
        
        Args:
            data: Market data DataFrame
            symbol: Symbol being analyzed
        
        Returns:
            Dictionary of event -> magnitude
        """
        events = {}
        
        if data.empty:
            return events
        
        # Detect events from data columns
        # Fed rate changes (detected from macro indicators)
        if 'fed_funds_rate' in data.columns:
            current_rate = data['fed_funds_rate'].iloc[-1]
            if pd.notna(current_rate):
                # Compare with recent average to detect hikes/cuts
                recent_avg = data['fed_funds_rate'].tail(10).mean()
                if current_rate > recent_avg * 1.01:  # 1% increase
                    events['fed_rate_hike'] = min(1.0, (current_rate - recent_avg) / recent_avg)
                elif current_rate < recent_avg * 0.99:  # 1% decrease
                    events['fed_rate_cut'] = min(1.0, (recent_avg - current_rate) / recent_avg)
        
        # DXY (Dollar Index) movements
        if 'dxy' in data.columns:
            dxy = data['dxy'].iloc[-1]
            if pd.notna(dxy):
                recent_avg = data['dxy'].tail(10).mean()
                if dxy > recent_avg * 1.02:  # 2% increase
                    events['dxy_increase'] = min(1.0, (dxy - recent_avg) / recent_avg)
                elif dxy < recent_avg * 0.98:  # 2% decrease
                    events['dxy_decrease'] = min(1.0, (recent_avg - dxy) / recent_avg)
        
        # VIX (Volatility Index) spikes
        if 'vix' in data.columns:
            vix = data['vix'].iloc[-1]
            if pd.notna(vix):
                if vix > 20:  # High volatility
                    events['vix_spike'] = min(1.0, (vix - 20) / 20)
        
        # Fear & Greed Index
        if 'fear_greed_index' in data.columns:
            fgi = data['fear_greed_index'].iloc[-1]
            if pd.notna(fgi):
                if fgi < 25:  # Extreme fear
                    events['extreme_fear'] = (25 - fgi) / 25
                elif fgi > 75:  # Extreme greed
                    events['extreme_greed'] = (fgi - 75) / 25
        
        # Price volatility events
        price_cols = [col for col in data.columns if col.lower() in ['close', 'price']]
        if price_cols:
            price_col = 'close' if 'close' in price_cols else price_cols[0]
            returns = data[price_col].pct_change().tail(24)  # Last 24 hours
            volatility = returns.std()
            if volatility > 0.05:  # 5% volatility
                events['high_volatility'] = min(1.0, volatility / 0.10)
        
        # On-chain events (detected from on-chain metrics)
        if 'exchange_netflow' in data.columns:
            netflow = data['exchange_netflow'].iloc[-1]
            if pd.notna(netflow):
                recent_avg = data['exchange_netflow'].tail(10).mean()
                if netflow < recent_avg * 0.8:  # Large outflow
                    events['exchange_outflow'] = min(1.0, abs(netflow - recent_avg) / abs(recent_avg))
                elif netflow > recent_avg * 1.2:  # Large inflow
                    events['exchange_inflow'] = min(1.0, (netflow - recent_avg) / recent_avg)
        
        if 'active_addresses' in data.columns:
            addresses = data['active_addresses'].iloc[-1]
            if pd.notna(addresses):
                recent_avg = data['active_addresses'].tail(10).mean()
                if addresses > recent_avg * 1.1:  # 10% increase
                    events['network_growth'] = min(1.0, (addresses - recent_avg) / recent_avg)
                elif addresses < recent_avg * 0.9:  # 10% decrease
                    events['network_decline'] = min(1.0, (recent_avg - addresses) / recent_avg)
        
        return events
    
    def explain_event_to_onchain(self,
                                 event: str,
                                 event_magnitude: float,
                                 onchain_metrics: List[str],
                                 context: Optional[str] = None) -> Dict[str, Any]:
        """
        Use Theia to explain how an event affects on-chain metrics
        
        Args:
            event: Event name (e.g., "fed_rate_hike")
            event_magnitude: Magnitude of the event (0-1)
            onchain_metrics: List of on-chain metrics to analyze
            context: Optional context
        
        Returns:
            Dictionary with explanations for each metric
        """
        if not self.theia:
            raise RuntimeError(
                f"Theia system is not initialized. Cannot explain {event} → on-chain metrics. "
                f"Please initialize Theia system with model loaded from HuggingFace source."
            )
        
        # Verify Theia model is actually loaded
        if not hasattr(self.theia, 'model') or self.theia.model is None:
            raise RuntimeError(
                f"Theia model is not loaded. Cannot explain {event} → on-chain metrics. "
                f"Please ensure Theia model is loaded from HuggingFace source: "
                f"Chainbase-Labs/Theia-Llama-3.1-8B-v1"
            )
        
        logger.info(f"Using Theia model to explain {event} → on-chain metrics")
        explanations = {}
        
        for metric in onchain_metrics:
            try:
                # Probe Theia for causal relationship (ACTUAL THEIA MODEL CALL)
                logger.debug(f"Probing Theia: {event} → {metric}")
                relationship = self.theia.probe_causal_relationship(
                    event=event,
                    metric=metric,
                    context=context or f"Analyzing how {event} affects {metric} in cryptocurrency markets"
                )
                
                # Verify this is a real Theia response, not a mock
                if relationship.get('explanation', '').startswith('Mock:'):
                    logger.warning(f"Received mock response for {event} → {metric}, Theia may not be loaded")
                else:
                    logger.debug(f"✅ Received Theia response for {event} → {metric}")
                
                # Extract explanation
                explanation_text = relationship.get('explanation', '')
                direction = relationship.get('direction', 'unknown')
                confidence = relationship.get('confidence', 0.5)
                exists = relationship.get('exists', False)
                
                if exists:
                    # Build explanation
                    direction_str = "increases" if direction == "positive" else "decreases" if direction == "negative" else "affects"
                    direction_arrow = "↑" if direction == "positive" else "↓" if direction == "negative" else "→"
                    
                    explanations[metric] = {
                        'event': event,
                        'metric': metric,
                        'event_magnitude': event_magnitude,
                        'direction': direction,
                        'direction_str': direction_str,
                        'direction_arrow': direction_arrow,
                        'confidence': confidence,
                        'explanation': explanation_text,
                        'theia_explanation': explanation_text,
                        'causal_chain': f"{event} → {metric} {direction_arrow}",
                        'full_explanation': (
                            f"The {event} (magnitude: {event_magnitude:.2f}) {direction_str} {metric}. "
                            f"{explanation_text}"
                        )
                    }
                else:
                    explanations[metric] = {
                        'event': event,
                        'metric': metric,
                        'exists': False,
                        'explanation': f"No significant causal relationship detected between {event} and {metric}"
                    }
                    
            except Exception as e:
                logger.warning(f"Could not get Theia explanation for {event} → {metric}: {e}")
                explanations[metric] = {
                    'event': event,
                    'metric': metric,
                    'error': str(e),
                    'explanation': f"Could not generate explanation: {e}"
                }
        
        return explanations
    
    def generate_comprehensive_explanation(self,
                                          events: Dict[str, float],
                                          onchain_metrics: List[str],
                                          data: pd.DataFrame,
                                          symbol: str,
                                          context: Optional[str] = None) -> Dict[str, Any]:
        """
        Generate comprehensive explanation of how events affect on-chain metrics
        
        Args:
            events: Dictionary of event -> magnitude
            onchain_metrics: List of on-chain metrics
            data: Market data
            symbol: Symbol
            context: Optional context
        
        Returns:
            Comprehensive explanation dictionary
        """
        all_explanations = {}
        
        for event, magnitude in events.items():
            metric_explanations = self.explain_event_to_onchain(
                event=event,
                event_magnitude=magnitude,
                onchain_metrics=onchain_metrics,
                context=context or f"Live prediction analysis for {symbol}"
            )
            
            all_explanations[event] = {
                'event': event,
                'magnitude': magnitude,
                'metric_explanations': metric_explanations,
                'affected_metrics': [m for m in onchain_metrics if m in metric_explanations and metric_explanations[m].get('exists', True)]
            }
        
        # Generate summary
        summary = self._generate_summary(all_explanations, events, onchain_metrics)
        
        return {
            'timestamp': datetime.now().isoformat(),
            'symbol': symbol,
            'events': events,
            'onchain_metrics': onchain_metrics,
            'explanations': all_explanations,
            'summary': summary
        }
    
    def _generate_summary(self,
                         all_explanations: Dict[str, Any],
                         events: Dict[str, float],
                         onchain_metrics: List[str]) -> str:
        """Generate summary of explanations"""
        summary_parts = []
        
        summary_parts.append("NEWS/EVENTS → ON-CHAIN METRICS EXPLANATION")
        summary_parts.append("="*80)
        summary_parts.append("")
        
        for event, event_data in all_explanations.items():
            magnitude = event_data.get('magnitude', 0.0)
            metric_explanations = event_data.get('metric_explanations', {})
            affected_metrics = event_data.get('affected_metrics', [])
            
            summary_parts.append(f"EVENT: {event.upper()} (Magnitude: {magnitude:.2f})")
            summary_parts.append("-"*80)
            
            if affected_metrics:
                summary_parts.append(f"Affects {len(affected_metrics)} on-chain metrics:")
                for metric in affected_metrics:
                    if metric in metric_explanations:
                        expl = metric_explanations[metric]
                        direction_arrow = expl.get('direction_arrow', '→')
                        explanation = expl.get('theia_explanation', expl.get('explanation', ''))
                        summary_parts.append(f"  • {metric}: {direction_arrow} {explanation[:100]}...")
            else:
                summary_parts.append("No significant effects on on-chain metrics detected.")
            
            summary_parts.append("")
        
        return "\n".join(summary_parts)
    
    def _generate_mock_explanation(self,
                                  event: str,
                                  event_magnitude: float,
                                  onchain_metrics: List[str]) -> Dict[str, Any]:
        """Generate mock explanation when Theia is not available"""
        explanations = {}
        
        # Mock relationships based on common knowledge
        mock_relationships = {
            'fed_rate_hike': {
                'exchange_netflow': ('negative', 'Fed rate hikes cause capital outflows from crypto exchanges'),
                'active_addresses': ('negative', 'Higher rates reduce network participation'),
                'hash_rate': ('negative', 'Mining becomes less profitable with higher rates')
            },
            'dxy_increase': {
                'exchange_netflow': ('negative', 'Stronger dollar leads to crypto outflows'),
                'active_addresses': ('negative', 'Dollar strength reduces crypto activity')
            },
            'vix_spike': {
                'exchange_netflow': ('negative', 'High volatility causes risk-off behavior'),
                'active_addresses': ('negative', 'Volatility reduces network participation')
            }
        }
        
        for metric in onchain_metrics:
            if event in mock_relationships and metric in mock_relationships[event]:
                direction, explanation = mock_relationships[event][metric]
                direction_arrow = "↓" if direction == "negative" else "↑"
                
                explanations[metric] = {
                    'event': event,
                    'metric': metric,
                    'event_magnitude': event_magnitude,
                    'direction': direction,
                    'direction_str': 'decreases' if direction == 'negative' else 'increases',
                    'direction_arrow': direction_arrow,
                    'confidence': 0.7,
                    'explanation': explanation,
                    'theia_explanation': explanation,
                    'causal_chain': f"{event} → {metric} {direction_arrow}",
                    'full_explanation': (
                        f"The {event} (magnitude: {event_magnitude:.2f}) {explanation}"
                    )
                }
            else:
                explanations[metric] = {
                    'event': event,
                    'metric': metric,
                    'exists': False,
                    'explanation': f"No known relationship between {event} and {metric}"
                }
        
        return explanations

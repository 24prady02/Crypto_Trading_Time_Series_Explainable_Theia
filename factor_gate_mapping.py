"""
Comprehensive Factor-to-Gate Mapping
Maps all on-chain and off-chain factors to logic gates activated by events
"""

from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum

@dataclass
class FactorGateMapping:
    """Mapping of a factor to its logic gate"""
    factor_name: str
    factor_type: str  # 'onchain', 'offchain', 'technical', 'macro'
    gate_name: str
    default_activation: float = 0.5
    description: str = ""

class FactorType(Enum):
    ONCHAIN = "onchain"
    OFFCHAIN = "offchain"
    TECHNICAL = "technical"
    MACRO = "macro"
    SENTIMENT = "sentiment"

class ComprehensiveFactorGateMapper:
    """
    Maps all on-chain and off-chain factors to logic gates
    Shows how events activate gates which affect causal estimates
    """
    
    def __init__(self):
        self.factor_mappings = self._initialize_comprehensive_mappings()
        self.event_factors = self._initialize_event_factor_relationships()
    
    def _initialize_comprehensive_mappings(self) -> Dict[str, FactorGateMapping]:
        """Initialize comprehensive mapping of all factors to gates"""
        
        mappings = {}
        
        # ============================================================
        # ON-CHAIN FACTORS
        # ============================================================
        
        # Exchange Flow Metrics
        mappings['exchange_netflow'] = FactorGateMapping(
            factor_name='exchange_netflow',
            factor_type='onchain',
            gate_name='exchange_flow_gate',
            description='Net flow of coins into/out of exchanges'
        )
        mappings['exchange_inflow'] = FactorGateMapping(
            factor_name='exchange_inflow',
            factor_type='onchain',
            gate_name='exchange_flow_gate',
            description='Coins flowing into exchanges'
        )
        mappings['exchange_outflow'] = FactorGateMapping(
            factor_name='exchange_outflow',
            factor_type='onchain',
            gate_name='exchange_flow_gate',
            description='Coins flowing out of exchanges'
        )
        mappings['exchange_reserves'] = FactorGateMapping(
            factor_name='exchange_reserves',
            factor_type='onchain',
            gate_name='exchange_reserve_gate',
            description='Total coins held in exchange wallets'
        )
        
        # Network Health Metrics
        mappings['active_addresses'] = FactorGateMapping(
            factor_name='active_addresses',
            factor_type='onchain',
            gate_name='network_activity_gate',
            description='Number of active addresses on network'
        )
        mappings['transaction_count'] = FactorGateMapping(
            factor_name='transaction_count',
            factor_type='onchain',
            gate_name='network_activity_gate',
            description='Total number of transactions'
        )
        mappings['transaction_volume'] = FactorGateMapping(
            factor_name='transaction_volume',
            factor_type='onchain',
            gate_name='network_activity_gate',
            description='Total transaction volume'
        )
        mappings['hash_rate'] = FactorGateMapping(
            factor_name='hash_rate',
            factor_type='onchain',
            gate_name='mining_health_gate',
            description='Network hash rate (mining power)'
        )
        mappings['difficulty'] = FactorGateMapping(
            factor_name='difficulty',
            factor_type='onchain',
            gate_name='mining_health_gate',
            description='Mining difficulty'
        )
        mappings['miner_revenue'] = FactorGateMapping(
            factor_name='miner_revenue',
            factor_type='onchain',
            gate_name='mining_health_gate',
            description='Total miner revenue'
        )
        mappings['miner_outflow'] = FactorGateMapping(
            factor_name='miner_outflow',
            factor_type='onchain',
            gate_name='mining_health_gate',
            description='Coins flowing out from miners'
        )
        
        # Valuation Metrics
        mappings['mvrvt_ratio'] = FactorGateMapping(
            factor_name='mvrvt_ratio',
            factor_type='onchain',
            gate_name='valuation_gate',
            description='Market Value to Realized Value ratio'
        )
        mappings['sopr'] = FactorGateMapping(
            factor_name='sopr',
            factor_type='onchain',
            gate_name='valuation_gate',
            description='Spent Output Profit Ratio'
        )
        mappings['nupl'] = FactorGateMapping(
            factor_name='nupl',
            factor_type='onchain',
            gate_name='valuation_gate',
            description='Net Unrealized Profit/Loss'
        )
        mappings['realized_cap'] = FactorGateMapping(
            factor_name='realized_cap',
            factor_type='onchain',
            gate_name='valuation_gate',
            description='Realized market capitalization'
        )
        
        # Whale Metrics
        mappings['whale_transactions'] = FactorGateMapping(
            factor_name='whale_transactions',
            factor_type='onchain',
            gate_name='whale_activity_gate',
            description='Large transactions (>$1M)'
        )
        mappings['whale_balance'] = FactorGateMapping(
            factor_name='whale_balance',
            factor_type='onchain',
            gate_name='whale_activity_gate',
            description='Total balance in whale addresses'
        )
        
        # ============================================================
        # OFF-CHAIN FACTORS
        # ============================================================
        
        # Market Sentiment
        mappings['fear_greed_index'] = FactorGateMapping(
            factor_name='fear_greed_index',
            factor_type='offchain',
            gate_name='sentiment_gate',
            description='Fear & Greed Index (0-100)'
        )
        mappings['social_volume'] = FactorGateMapping(
            factor_name='social_volume',
            factor_type='offchain',
            gate_name='sentiment_gate',
            description='Social media mention volume'
        )
        mappings['weighted_sentiment'] = FactorGateMapping(
            factor_name='weighted_sentiment',
            factor_type='offchain',
            gate_name='sentiment_gate',
            description='Weighted social sentiment score'
        )
        mappings['news_sentiment'] = FactorGateMapping(
            factor_name='news_sentiment',
            factor_type='offchain',
            gate_name='sentiment_gate',
            description='News article sentiment'
        )
        
        # Derivatives Metrics
        mappings['funding_rate'] = FactorGateMapping(
            factor_name='funding_rate',
            factor_type='offchain',
            gate_name='derivatives_gate',
            description='Perpetual futures funding rate'
        )
        mappings['open_interest'] = FactorGateMapping(
            factor_name='open_interest',
            factor_type='offchain',
            gate_name='derivatives_gate',
            description='Total open interest in derivatives'
        )
        mappings['long_short_ratio'] = FactorGateMapping(
            factor_name='long_short_ratio',
            factor_type='offchain',
            gate_name='derivatives_gate',
            description='Ratio of long to short positions'
        )
        mappings['put_call_ratio'] = FactorGateMapping(
            factor_name='put_call_ratio',
            factor_type='offchain',
            gate_name='derivatives_gate',
            description='Options put/call ratio'
        )
        
        # DeFi Metrics
        mappings['tvl'] = FactorGateMapping(
            factor_name='tvl',
            factor_type='offchain',
            gate_name='defi_gate',
            description='Total Value Locked in DeFi'
        )
        mappings['dex_volume'] = FactorGateMapping(
            factor_name='dex_volume',
            factor_type='offchain',
            gate_name='defi_gate',
            description='DEX trading volume'
        )
        mappings['lending_rates'] = FactorGateMapping(
            factor_name='lending_rates',
            factor_type='offchain',
            gate_name='defi_gate',
            description='DeFi lending interest rates'
        )
        
        # ============================================================
        # MACRO FACTORS
        # ============================================================
        
        mappings['fed_funds_rate'] = FactorGateMapping(
            factor_name='fed_funds_rate',
            factor_type='macro',
            gate_name='macro_policy_gate',
            description='Federal Reserve interest rate'
        )
        mappings['dxy'] = FactorGateMapping(
            factor_name='dxy',
            factor_type='macro',
            gate_name='macro_policy_gate',
            description='US Dollar Index'
        )
        mappings['vix'] = FactorGateMapping(
            factor_name='vix',
            factor_type='macro',
            gate_name='macro_policy_gate',
            description='VIX volatility index'
        )
        mappings['treasury_10y'] = FactorGateMapping(
            factor_name='treasury_10y',
            factor_type='macro',
            gate_name='macro_policy_gate',
            description='10-year Treasury yield'
        )
        mappings['sp500'] = FactorGateMapping(
            factor_name='sp500',
            factor_type='macro',
            gate_name='macro_policy_gate',
            description='S&P 500 index'
        )
        mappings['gold_price'] = FactorGateMapping(
            factor_name='gold_price',
            factor_type='macro',
            gate_name='macro_policy_gate',
            description='Gold price'
        )
        
        # ============================================================
        # TECHNICAL FACTORS
        # ============================================================
        
        mappings['rsi_14'] = FactorGateMapping(
            factor_name='rsi_14',
            factor_type='technical',
            gate_name='technical_momentum_gate',
            description='14-period RSI'
        )
        mappings['macd'] = FactorGateMapping(
            factor_name='macd',
            factor_type='technical',
            gate_name='technical_momentum_gate',
            description='MACD indicator'
        )
        mappings['bollinger_position'] = FactorGateMapping(
            factor_name='bollinger_position',
            factor_type='technical',
            gate_name='technical_volatility_gate',
            description='Position within Bollinger Bands'
        )
        mappings['volatility_20'] = FactorGateMapping(
            factor_name='volatility_20',
            factor_type='technical',
            gate_name='technical_volatility_gate',
            description='20-period volatility'
        )
        mappings['moving_avg_20'] = FactorGateMapping(
            factor_name='moving_avg_20',
            factor_type='technical',
            gate_name='technical_trend_gate',
            description='20-period moving average'
        )
        mappings['moving_avg_50'] = FactorGateMapping(
            factor_name='moving_avg_50',
            factor_type='technical',
            gate_name='technical_trend_gate',
            description='50-period moving average'
        )
        
        return mappings
    
    def _initialize_event_factor_relationships(self) -> Dict[str, List[str]]:
        """
        Define which events activate which factor gates
        This is the KEY mapping: Events → Gates → Factors
        """
        
        return {
            # Macro Events
            'fed_rate_hike': [
                'exchange_netflow', 'exchange_outflow',  # Capital flight
                'active_addresses',  # Reduced activity
                'fear_greed_index',  # Increased fear
                'funding_rate',  # Derivatives impact
                'next_1d_return', 'next_5d_return'  # Price impact
            ],
            'fed_rate_cut': [
                'exchange_inflow',  # Capital inflow
                'active_addresses',  # Increased activity
                'fear_greed_index',  # Increased greed
                'next_1d_return', 'next_5d_return'
            ],
            'bitcoin_halving': [
                'hash_rate',  # Miners invest more
                'difficulty',  # Network adjusts
                'miner_revenue',  # Changes revenue
                'active_addresses',  # Increased interest
                'next_21d_return', 'next_90d_return'  # Long-term impact
            ],
            'regulatory_news': [
                'exchange_netflow',  # Capital flight
                'active_addresses',  # Reduced activity
                'fear_greed_index',  # Fear spike
                'social_volume',  # Increased discussion
                'next_1d_return', 'next_5d_return'
            ],
            'exchange_hack': [
                'exchange_netflow', 'exchange_outflow',  # Massive outflows
                'fear_greed_index',  # Extreme fear
                'active_addresses',  # Reduced activity
                'next_1d_return', 'next_5d_return'
            ],
            'whale_movement': [
                'exchange_netflow',  # Large flows
                'whale_transactions',  # Direct metric
                'transaction_volume',  # Volume spike
                'next_1d_return', 'next_5d_return'
            ],
            'miner_selloff': [
                'miner_outflow',  # Direct metric
                'exchange_inflow',  # Miners selling
                'hash_rate',  # May decrease
                'next_1d_return', 'next_5d_return'
            ],
            'institutional_adoption': [
                'exchange_netflow',  # Accumulation
                'active_addresses',  # Growth
                'tvl',  # DeFi growth
                'next_21d_return', 'next_90d_return'
            ],
            'market_crash': [
                'exchange_netflow',  # Panic selling
                'fear_greed_index',  # Extreme fear
                'funding_rate',  # Negative funding
                'active_addresses',  # Reduced activity
                'next_1d_return', 'next_5d_return'
            ],
            'bull_market_start': [
                'exchange_netflow',  # Accumulation
                'fear_greed_index',  # Greed building
                'active_addresses',  # Growing activity
                'social_volume',  # Increased discussion
                'next_21d_return', 'next_90d_return'
            ]
        }
    
    def get_gates_for_factor(self, factor_name: str) -> List[str]:
        """Get all gate names that affect a factor"""
        if factor_name in self.factor_mappings:
            return [self.factor_mappings[factor_name].gate_name]
        return []
    
    def get_factors_for_event(self, event_name: str) -> List[str]:
        """Get all factors affected by an event"""
        return self.event_factors.get(event_name, [])
    
    def get_events_for_factor(self, factor_name: str) -> List[str]:
        """Get all events that affect a factor"""
        events = []
        for event, factors in self.event_factors.items():
            if factor_name in factors:
                events.append(event)
        return events
    
    def get_all_onchain_factors(self) -> List[str]:
        """Get all on-chain factors"""
        return [f.factor_name for f in self.factor_mappings.values() 
                if f.factor_type == 'onchain']
    
    def get_all_offchain_factors(self) -> List[str]:
        """Get all off-chain factors"""
        return [f.factor_name for f in self.factor_mappings.values() 
                if f.factor_type == 'offchain']
    
    def get_all_technical_factors(self) -> List[str]:
        """Get all technical factors"""
        return [f.factor_name for f in self.factor_mappings.values() 
                if f.factor_type == 'technical']
    
    def get_all_macro_factors(self) -> List[str]:
        """Get all macro factors"""
        return [f.factor_name for f in self.factor_mappings.values() 
                if f.factor_type == 'macro']
    
    def create_gate_activation_map(self, event_inputs: Dict[str, float]) -> Dict[str, Dict[str, float]]:
        """
        Create map of: factor → gate → activation_value
        
        This shows how events activate gates which then affect factors
        """
        activation_map = {}
        
        for event, magnitude in event_inputs.items():
            affected_factors = self.get_factors_for_event(event)
            
            for factor in affected_factors:
                if factor not in activation_map:
                    activation_map[factor] = {}
                
                # Get gate for this factor
                gates = self.get_gates_for_factor(factor)
                for gate in gates:
                    # Activation = event magnitude * relationship strength
                    # Relationship strength based on event type
                    if event == 'fed_rate_hike' and 'exchange' in factor:
                        strength = 0.9  # Strong relationship
                    elif event == 'bitcoin_halving' and 'hash' in factor:
                        strength = 0.95  # Very strong
                    elif event == 'regulatory_news' and 'fear' in factor:
                        strength = 0.85  # Strong
                    else:
                        strength = 0.7  # Default
                    
                    activation = min(1.0, magnitude * strength)
                    activation_map[factor][gate] = activation
        
        return activation_map
    
    def explain_gate_activation(self, event: str, factor: str, activation: float) -> str:
        """Generate explanation of how event activates gate for factor"""
        events = self.get_events_for_factor(factor)
        
        if event not in events:
            return f"Event '{event}' does not directly affect '{factor}'"
        
        mapping = self.factor_mappings.get(factor)
        if not mapping:
            return f"Factor '{factor}' not found in mappings"
        
        gate = mapping.gate_name
        factor_type = mapping.factor_type
        
        explanation = (
            f"Event '{event}' activates the '{gate}' logic gate "
            f"(activation: {activation:.2f}), which affects the {factor_type} factor "
            f"'{factor}'. This gate activation modifies the causal estimate for "
            f"'{event} → {factor}' in the DML framework."
        )
        
        return explanation

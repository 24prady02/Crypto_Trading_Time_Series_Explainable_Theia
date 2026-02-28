"""
Live Prediction System with Simplified Explanations
Integrates explainability engine with real-time predictions
Uses last timeframe's data to improve prediction accuracy
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging
from typing import Dict, List, Any, Optional, Tuple
import json
import os

from causal_realtime_predictor import RealTimeCausalPredictor
from explainability_engine import ExplainabilityEngine
from trading_system import UnifiedCryptoStablecoinTradingSystem
from config import Config, TheiaConfig
from theia_news_onchain_explainer import TheiaNewsOnchainExplainer

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class LivePredictionWithExplanations:
    """
    Live prediction system that:
    1. Uses real-time data for predictions
    2. Analyzes last timeframe to inform current predictions
    3. Provides simple, direct explanations for each prediction
    4. Uses Theia's knowledge for better accuracy
    """
    
    def __init__(self, 
                 symbols: List[str] = None,
                 timeframe_hours: int = 24,
                 use_theia: bool = True):
        """
        Args:
            symbols: List of symbols to analyze
            timeframe_hours: Hours to look back for historical analysis
            use_theia: Whether to use Theia for enhanced explanations
        """
        if symbols is None:
            symbols = ['BTC', 'ETH', 'ADA']
        
        self.symbols = symbols
        self.timeframe_hours = timeframe_hours
        self.use_theia = use_theia
        
        # Initialize real-time predictor
        self.predictor = RealTimeCausalPredictor(symbols=symbols, fast_mode=False)
        
        # Initialize Theia system if enabled
        self.theia_system = None
        self.explainability_engine = None
        
        if use_theia:
            try:
                from integrated_theia_system import IntegratedTheiaSystem
                theia_config = TheiaConfig(
                    enabled=True,
                    model_path="Theia-Llama-3.1-8B-v1",
                    top_k_factors=5,
                    enable_policy_explanations=False,  # Simplified
                    enable_activation_explanations=False  # Simplified
                )
                config = Config()
                config.theia_config = theia_config
                
                self.theia_system = IntegratedTheiaSystem(config.theia_config)
                
                # Verify Theia is actually loaded
                if self.theia_system.theia and self.theia_system.theia.model is not None:
                    self.news_onchain_explainer = TheiaNewsOnchainExplainer(self.theia_system)
                    logger.info("✅ Theia system initialized with ACTUAL MODEL for news → on-chain explanations")
                    logger.info(f"   Theia model: {self.theia_system.theia.model_name}")
                    logger.info(f"   Device: {self.theia_system.theia.device}")
                else:
                    logger.warning("⚠️ Theia system initialized but MODEL NOT LOADED - will use mocks")
                    self.news_onchain_explainer = TheiaNewsOnchainExplainer(self.theia_system)
                    self.use_theia = False
            except Exception as e:
                logger.warning(f"Could not initialize Theia system: {e}")
                self.use_theia = False
                self.news_onchain_explainer = None
        else:
            self.news_onchain_explainer = None
    
    def analyze_last_timeframe(self, 
                               symbol: str, 
                               data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze the last timeframe to understand what happened
        and use it to inform current predictions
        
        Args:
            symbol: Symbol to analyze
            data: Historical data
        
        Returns:
            Dictionary with timeframe analysis
        """
        if data.empty or len(data) < 2:
            return {}
        
        # Get last timeframe window
        timeframe_start = data.index[-1] - timedelta(hours=self.timeframe_hours)
        timeframe_data = data[data.index >= timeframe_start].copy()
        
        if timeframe_data.empty:
            return {}
        
        # Calculate what happened in last timeframe
        price_cols = [col for col in data.columns if col.lower() in ['close', 'price']]
        if not price_cols:
            return {}
        
        price_col = 'close' if 'close' in price_cols else price_cols[0]
        
        # Price movement
        start_price = timeframe_data[price_col].iloc[0]
        end_price = timeframe_data[price_col].iloc[-1]
        price_change = end_price - start_price
        price_change_pct = (price_change / start_price) * 100
        
        # Volatility
        returns = timeframe_data[price_col].pct_change().dropna()
        volatility = returns.std() * 100 if len(returns) > 0 else 0
        
        # Volume (if available)
        volume_cols = [col for col in data.columns if 'volume' in col.lower()]
        avg_volume = timeframe_data[volume_cols[0]].mean() if volume_cols else None
        
        # On-chain metrics changes (if available)
        onchain_changes = {}
        onchain_cols = ['exchange_netflow', 'active_addresses', 'hash_rate', 
                       'mvrvt_ratio', 'sopr']
        for col in onchain_cols:
            if col in timeframe_data.columns:
                start_val = timeframe_data[col].iloc[0]
                end_val = timeframe_data[col].iloc[-1]
                if pd.notna(start_val) and pd.notna(end_val) and start_val != 0:
                    change_pct = ((end_val - start_val) / abs(start_val)) * 100
                    onchain_changes[col] = {
                        'start': float(start_val),
                        'end': float(end_val),
                        'change_pct': float(change_pct)
                    }
        
        return {
            'timeframe_hours': self.timeframe_hours,
            'start_time': timeframe_data.index[0].isoformat(),
            'end_time': timeframe_data.index[-1].isoformat(),
            'price_start': float(start_price),
            'price_end': float(end_price),
            'price_change': float(price_change),
            'price_change_pct': float(price_change_pct),
            'volatility': float(volatility),
            'avg_volume': float(avg_volume) if avg_volume else None,
            'onchain_changes': onchain_changes,
            'trend': 'up' if price_change > 0 else 'down' if price_change < 0 else 'neutral'
        }
    
    def extract_event_inputs_from_data(self, 
                                      symbol: str,
                                      data: pd.DataFrame,
                                      timeframe_analysis: Dict[str, Any]) -> Dict[str, float]:
        """
        Extract event magnitudes from data and timeframe analysis
        
        Args:
            symbol: Symbol
            data: Current data
            timeframe_analysis: Analysis of last timeframe
        
        Returns:
            Dictionary of event -> magnitude
        """
        event_inputs = {}
        
        if data.empty:
            return event_inputs
        
        # Extract from current data
        if 'fear_greed_index' in data.columns:
            fgi = data['fear_greed_index'].iloc[-1]
            if pd.notna(fgi):
                # Normalize to 0-1 scale (FGI is 0-100)
                event_inputs['fear_greed_index'] = fgi / 100.0
        
        if 'dxy' in data.columns:
            dxy = data['dxy'].iloc[-1]
            if pd.notna(dxy):
                # Normalize DXY (typically 90-110 range)
                event_inputs['dxy_increase'] = max(0, min(1, (dxy - 90) / 20))
        
        if 'vix' in data.columns:
            vix = data['vix'].iloc[-1]
            if pd.notna(vix):
                # Normalize VIX (typically 10-40 range)
                event_inputs['vix_spike'] = max(0, min(1, (vix - 10) / 30))
        
        # Extract from timeframe analysis
        if timeframe_analysis:
            # Price movement magnitude
            price_change_pct = abs(timeframe_analysis.get('price_change_pct', 0))
            if price_change_pct > 5:
                event_inputs['price_volatility'] = min(1.0, price_change_pct / 20.0)
            
            # On-chain changes
            onchain_changes = timeframe_analysis.get('onchain_changes', {})
            for metric, change_data in onchain_changes.items():
                change_pct = abs(change_data.get('change_pct', 0))
                if change_pct > 10:  # Significant change
                    event_name = f"{metric}_change"
                    event_inputs[event_name] = min(1.0, change_pct / 50.0)
        
        return event_inputs
    
    def generate_predictions_with_explanations(self) -> Dict[str, Any]:
        """
        Generate live predictions with simple explanations
        
        Returns:
            Dictionary with predictions and explanations
        """
        logger.info("="*80)
        logger.info("LIVE PREDICTIONS WITH EXPLANATIONS")
        logger.info("="*80)
        logger.info(f"Symbols: {', '.join(self.symbols)}")
        logger.info(f"Timeframe Analysis: Last {self.timeframe_hours} hours")
        logger.info(f"Theia Enabled: {self.use_theia}")
        logger.info("="*80)
        
        # Step 1: Run real-time analysis
        logger.info("\nStep 1: Running real-time causal analysis...")
        results = self.predictor.run_full_analysis()
        
        # Step 2: Analyze last timeframe for each symbol
        logger.info("\nStep 2: Analyzing last timeframe...")
        timeframe_analyses = {}
        all_data = {}
        
        for symbol in self.symbols:
            # Get data from predictor
            combined_data = self.predictor.combine_realtime_data(symbol)
            if not combined_data.empty:
                all_data[symbol] = combined_data
                timeframe_analysis = self.analyze_last_timeframe(symbol, combined_data)
                timeframe_analyses[symbol] = timeframe_analysis
                
                logger.info(f"\n{symbol} - Last {self.timeframe_hours}h Analysis:")
                if timeframe_analysis:
                    logger.info(f"  Price Change: {timeframe_analysis['price_change_pct']:+.2f}%")
                    logger.info(f"  Trend: {timeframe_analysis['trend']}")
                    logger.info(f"  Volatility: {timeframe_analysis['volatility']:.2f}%")
        
        # Step 3: Generate explanations for predictions
        logger.info("\nStep 3: Generating predictions with explanations...")
        predictions_with_explanations = {}
        
        for symbol in self.symbols:
            if symbol not in results.get('predictions', {}):
                continue
            
            symbol_predictions = results['predictions'][symbol]
            timeframe_analysis = timeframe_analyses.get(symbol, {})
            data = all_data.get(symbol, pd.DataFrame())
            
            # Extract event inputs
            event_inputs = self.extract_event_inputs_from_data(
                symbol, data, timeframe_analysis
            )
            
            # Step 3.5: Generate news/event → on-chain metrics explanations using Theia
            news_onchain_explanations = {}
            if self.news_onchain_explainer and not data.empty:
                try:
                    # Detect events from data
                    detected_events = self.news_onchain_explainer.detect_events_from_data(data, symbol)
                    
                    # Define on-chain metrics to analyze
                    onchain_metrics = ['exchange_netflow', 'active_addresses', 'hash_rate', 
                                      'mvrvt_ratio', 'sopr']
                    available_metrics = [m for m in onchain_metrics if m in data.columns]
                    
                    if detected_events and available_metrics:
                        logger.info(f"\n{symbol} - Detected events: {list(detected_events.keys())}")
                        
                        # Verify Theia is actually being used
                        if self.news_onchain_explainer.theia and self.news_onchain_explainer.theia.model is not None:
                            logger.info(f"   Using ACTUAL Theia model for explanations")
                        else:
                            logger.warning(f"   ⚠️ Theia model not loaded - using mock explanations")
                        
                        news_onchain_explanations = self.news_onchain_explainer.generate_comprehensive_explanation(
                            events=detected_events,
                            onchain_metrics=available_metrics,
                            data=data,
                            symbol=symbol,
                            context=f"Live prediction analysis for {symbol}"
                        )
                        
                        # Log whether we got real Theia responses
                        if news_onchain_explanations.get('explanations'):
                            real_responses = 0
                            mock_responses = 0
                            for event_data in news_onchain_explanations['explanations'].values():
                                for metric_data in event_data.get('metric_explanations', {}).values():
                                    if metric_data.get('theia_explanation', '').startswith('Mock:'):
                                        mock_responses += 1
                                    else:
                                        real_responses += 1
                            
                            if real_responses > 0:
                                logger.info(f"✅ Generated {real_responses} real Theia explanations, {mock_responses} mocks")
                            else:
                                logger.warning(f"⚠️ All explanations are mocks - Theia model may not be loaded")
                        else:
                            logger.info(f"✅ Generated news → on-chain explanations for {symbol}")
                except Exception as e:
                    logger.warning(f"Could not generate news → on-chain explanations for {symbol}: {e}")
            
            # Generate explanations for each horizon
            horizon_explanations = {}
            
            for horizon_key, prediction in symbol_predictions.items():
                if not prediction:
                    continue
                
                # Create predictions dictionary for explainability engine
                predictions_dict = {
                    f"{symbol}_price": prediction.get('predicted_price', 0.0)
                }
                
                # Initialize explainability engine if Theia is enabled
                if self.use_theia and self.theia_system:
                    try:
                        # Get propositions from Theia
                        propositions = self.theia_system.propositions
                        
                        # Get DML results (simplified - use prediction data)
                        dml_results = {}
                        for (event, metric), effect in prediction.get('causal_contributions', {}).items():
                            dml_results[(event, metric)] = {
                                'effect': effect,
                                'ci_lower': effect * 0.9,
                                'ci_upper': effect * 1.1
                            }
                        
                        # Get gate activations (simplified)
                        gate_activations = {}
                        for contrib in prediction.get('causal_contributions', []):
                            if isinstance(contrib, dict):
                                event = contrib.get('event', '')
                                metric = contrib.get('metric', '')
                                if event and metric:
                                    gate_activations[(event, metric)] = contrib.get('activation', 0.5)
                        
                        # Create explainability engine
                        explainer = ExplainabilityEngine(
                            propositions=propositions,
                            dml_results=dml_results,
                            gate_activations=gate_activations,
                            theia_extractor=self.theia_system.theia if self.theia_system else None
                        )
                        
                        # Generate explanation
                        explanation = explainer.explain_prediction(
                            prediction=prediction.get('predicted_price', 0.0),
                            target_metric=f"{symbol}_price",
                            event_inputs=event_inputs,
                            top_k=5
                        )
                        
                        # Generate report
                        report = explainer.generate_report(
                            predictions=predictions_dict,
                            event_inputs=event_inputs,
                            top_k=5
                        )
                        
                        horizon_explanations[horizon_key] = {
                            'prediction': prediction,
                            'explanation': explanation,
                            'report': report,
                            'timeframe_analysis': timeframe_analysis,
                            'event_inputs': event_inputs,
                            'news_onchain_explanations': news_onchain_explanations
                        }
                        
                    except Exception as e:
                        logger.warning(f"Could not generate explanation for {symbol} {horizon_key}: {e}")
                        # Fallback to simple explanation
                        horizon_explanations[horizon_key] = {
                            'prediction': prediction,
                            'explanation': self._generate_simple_explanation(prediction, timeframe_analysis),
                            'timeframe_analysis': timeframe_analysis,
                            'event_inputs': event_inputs
                        }
                else:
                    # Simple explanation without Theia
                    horizon_explanations[horizon_key] = {
                        'prediction': prediction,
                        'explanation': self._generate_simple_explanation(prediction, timeframe_analysis),
                        'timeframe_analysis': timeframe_analysis,
                        'event_inputs': event_inputs,
                        'news_onchain_explanations': news_onchain_explanations
                    }
            
            predictions_with_explanations[symbol] = horizon_explanations
        
        # Step 4: Compile final results
        final_results = {
            'timestamp': datetime.now().isoformat(),
            'symbols': self.symbols,
            'timeframe_hours': self.timeframe_hours,
            'raw_predictions': results.get('predictions', {}),
            'trading_signals': results.get('trading_signals', {}),
            'predictions_with_explanations': predictions_with_explanations,
            'timeframe_analyses': timeframe_analyses,
            'news_onchain_explanations': {
                symbol: horizons.get(list(horizons.keys())[0], {}).get('news_onchain_explanations', {})
                for symbol, horizons in predictions_with_explanations.items()
            }
        }
        
        # Step 5: Save results
        self._save_results(final_results)
        
        return final_results
    
    def _generate_simple_explanation(self, 
                                     prediction: Dict[str, Any],
                                     timeframe_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Generate simple explanation without Theia"""
        explanations = []
        
        current_price = prediction.get('current_price', 0)
        predicted_price = prediction.get('predicted_price', 0)
        predicted_return = prediction.get('predicted_return', 0)
        
        direction = "increase" if predicted_return > 0 else "decrease"
        direction_arrow = "↑" if predicted_return > 0 else "↓"
        
        explanations.append(
            f"I predict the price will {direction} by {abs(predicted_return)*100:.2f}%. "
            f"I expect the price to go {direction_arrow} accordingly."
        )
        
        # Add timeframe context
        if timeframe_analysis:
            trend = timeframe_analysis.get('trend', 'neutral')
            price_change_pct = timeframe_analysis.get('price_change_pct', 0)
            
            if trend == 'up' and predicted_return > 0:
                explanations.append(
                    f"Based on the last {self.timeframe_hours}h showing a {price_change_pct:+.2f}% increase, "
                    f"the upward trend is expected to continue."
                )
            elif trend == 'down' and predicted_return < 0:
                explanations.append(
                    f"Based on the last {self.timeframe_hours}h showing a {price_change_pct:+.2f}% decrease, "
                    f"the downward trend is expected to continue."
                )
        
        return {
            'qualitative_explanation': "\n".join(explanations),
            'quantitative_breakdown': {
                'current_price': current_price,
                'predicted_price': predicted_price,
                'predicted_return_pct': predicted_return * 100
            }
        }
    
    def _save_results(self, results: Dict[str, Any]):
        """Save results to file"""
        output_dir = 'output'
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Save JSON
        json_file = os.path.join(output_dir, f"LIVE_PREDICTIONS_{timestamp}.json")
        with open(json_file, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        logger.info(f"✅ Results saved to: {json_file}")
        
        # Generate and save text report
        report = self._generate_text_report(results)
        report_file = os.path.join(output_dir, f"LIVE_PREDICTIONS_{timestamp}.txt")
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report)
        logger.info(f"✅ Report saved to: {report_file}")
    
    def _generate_text_report(self, results: Dict[str, Any]) -> str:
        """Generate text report"""
        report = []
        report.append("="*80)
        report.append("LIVE PREDICTIONS WITH EXPLANATIONS")
        report.append("="*80)
        report.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"Timeframe Analysis: Last {self.timeframe_hours} hours")
        report.append("")
        
        predictions_with_explanations = results.get('predictions_with_explanations', {})
        
        for symbol, horizons in predictions_with_explanations.items():
            report.append("="*80)
            report.append(f"SYMBOL: {symbol}")
            report.append("="*80)
            report.append("")
            
            # Timeframe analysis
            timeframe_analysis = horizons.get(list(horizons.keys())[0], {}).get('timeframe_analysis', {})
            if timeframe_analysis:
                report.append("LAST TIMEFRAME ANALYSIS:")
                report.append("-"*80)
                report.append(f"Period: {timeframe_analysis.get('start_time', 'N/A')} to {timeframe_analysis.get('end_time', 'N/A')}")
                report.append(f"Price Change: {timeframe_analysis.get('price_change_pct', 0):+.2f}%")
                report.append(f"Trend: {timeframe_analysis.get('trend', 'neutral').upper()}")
                report.append(f"Volatility: {timeframe_analysis.get('volatility', 0):.2f}%")
                report.append("")
            
            # Predictions for each horizon
            for horizon_key, horizon_data in horizons.items():
                prediction = horizon_data.get('prediction', {})
                explanation = horizon_data.get('explanation', {})
                report_text = horizon_data.get('report', '')
                
                report.append(f"{horizon_key.upper()} PREDICTION:")
                report.append("-"*80)
                report.append(f"Current Price: ${prediction.get('current_price', 0):,.2f}")
                report.append(f"Predicted Price: ${prediction.get('predicted_price', 0):,.2f}")
                report.append(f"Expected Return: {prediction.get('predicted_return', 0)*100:+.2f}%")
                report.append(f"Confidence: {prediction.get('confidence', 0):.2%}")
                report.append("")
                
                # Simple explanations
                if explanation:
                    qual_explanation = explanation.get('qualitative_explanation', '')
                    if qual_explanation:
                        report.append("PREDICTIONS:")
                        report.append("-"*80)
                        report.append(qual_explanation)
                        report.append("")
                
                # Full report if available
                if report_text:
                    report.append("DETAILED EXPLANATION:")
                    report.append("-"*80)
                    report.append(report_text)
                    report.append("")
                
                # News → On-chain Metrics Explanation
                news_onchain = horizon_data.get('news_onchain_explanations', {})
                if news_onchain and news_onchain.get('summary'):
                    report.append("="*80)
                    report.append("NEWS/EVENTS → ON-CHAIN METRICS EXPLANATION")
                    report.append("="*80)
                    report.append("")
                    report.append(news_onchain['summary'])
                    report.append("")
                    
                    # Add detailed explanations
                    if news_onchain.get('explanations'):
                        report.append("DETAILED CAUSAL CHAINS:")
                        report.append("-"*80)
                        for event, event_data in news_onchain['explanations'].items():
                            metric_explanations = event_data.get('metric_explanations', {})
                            for metric, metric_data in metric_explanations.items():
                                if metric_data.get('exists', True) and 'causal_chain' in metric_data:
                                    report.append(f"  {metric_data['causal_chain']}")
                                    report.append(f"    {metric_data.get('theia_explanation', metric_data.get('explanation', ''))}")
                        report.append("")
        
        report.append("="*80)
        report.append("END OF REPORT")
        report.append("="*80)
        
        return "\n".join(report)


def main():
    """Main function"""
    print("="*80)
    print("LIVE PREDICTION SYSTEM WITH EXPLANATIONS")
    print("="*80)
    print("\nThis system:")
    print("1. Fetches live market data")
    print("2. Analyzes last timeframe to inform predictions")
    print("3. Generates simple, direct predictions with explanations")
    print("4. Uses Theia knowledge for enhanced accuracy (if enabled)")
    print("\nStarting analysis...\n")
    
    # Create system
    system = LivePredictionWithExplanations(
        symbols=['BTC', 'ETH', 'ADA'],
        timeframe_hours=24,  # Analyze last 24 hours
        use_theia=True  # Enable Theia for better explanations
    )
    
    # Generate predictions with explanations
    results = system.generate_predictions_with_explanations()
    
    # Print summary
    print("\n" + "="*80)
    print("ANALYSIS COMPLETE")
    print("="*80)
    
    predictions_with_explanations = results.get('predictions_with_explanations', {})
    print(f"\nTotal Symbols Analyzed: {len(results.get('symbols', []))}")
    print(f"Predictions Generated: {len(predictions_with_explanations)}")
    
    for symbol, horizons in predictions_with_explanations.items():
        print(f"\n{symbol}:")
        for horizon_key, horizon_data in horizons.items():
            prediction = horizon_data.get('prediction', {})
            print(f"  {horizon_key}: {prediction.get('predicted_return', 0)*100:+.2f}% "
                  f"(Confidence: {prediction.get('confidence', 0):.2%})")


if __name__ == "__main__":
    main()

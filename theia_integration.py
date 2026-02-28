"""
Theia D²ORA Integration Module
Loads and interfaces with Theia-Llama-3.1-8B-v1 model for crypto knowledge extraction

Model Source: https://huggingface.co/Chainbase-Labs/Theia-Llama-3.1-8B-v1
"""

import os
import logging
from typing import Dict, List, Optional, Tuple, Any
from datetime import datetime
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
import numpy as np

logger = logging.getLogger(__name__)

class TheiaKnowledgeExtractor:
    """
    Interface to Theia's D²ORA crypto-oriented parameter matrix
    
    Theia is a fine-tuned Llama-3.1-8B model trained on crypto domain knowledge
    using D-DoRA (Decentralized Weight-Decomposed Low-Rank Adaptation).
    This class provides methods to extract implicit causal knowledge from the model.
    """
    
    def __init__(self, 
                 model_name: str = "Chainbase-Labs/Theia-Llama-3.1-8B-v1",
                 device: Optional[str] = None,
                 load_in_8bit: bool = True,
                 cache_dir: Optional[str] = None):
        """
        Initialize Theia model
        
        Args:
            model_name: HuggingFace model identifier
            device: Device to load model on ('cuda', 'cpu', or None for auto)
            load_in_8bit: Whether to use 8-bit quantization (reduces memory)
            cache_dir: Directory to cache model files
        """
        self.model_name = model_name
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.load_in_8bit = load_in_8bit
        self.cache_dir = cache_dir
        
        self.tokenizer = None
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Load Theia model and tokenizer"""
        try:
            logger.info(f"Loading Theia model: {self.model_name}")
            
            # Load tokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name,
                cache_dir=self.cache_dir,
                trust_remote_code=True
            )
            
            # Configure quantization if requested
            # Note: bitsandbytes may not work on Windows, so we'll try and fallback
            quantization_config = None
            if self.load_in_8bit and self.device == "cuda":
                try:
                    import sys
                    # On Windows, bitsandbytes can be problematic, so we'll skip it
                    if sys.platform == 'win32':
                        logger.warning("Skipping 8-bit quantization on Windows (bitsandbytes compatibility)")
                        quantization_config = None
                    else:
                        quantization_config = BitsAndBytesConfig(
                            load_in_8bit=True,
                            llm_int8_threshold=6.0
                        )
                except Exception as e:
                    logger.warning(f"Could not configure 8-bit quantization: {e}. Using full precision.")
                    quantization_config = None
            
            # Load model
            if self.device == "cuda":
                # Use device_map="auto" with CPU offloading for 6GB GPU
                # This will put some layers on GPU and some on CPU automatically
                self.model = AutoModelForCausalLM.from_pretrained(
                    self.model_name,
                    cache_dir=self.cache_dir,
                    device_map="auto",  # Auto-distribute between GPU and CPU
                    quantization_config=quantization_config,
                    trust_remote_code=True,
                    torch_dtype=torch.float16,
                    low_cpu_mem_usage=True,
                    max_memory={0: "5GB", "cpu": "30GB"}  # Use 5GB GPU, rest on CPU
                )
                logger.info(f"Model loaded with auto device mapping (GPU + CPU offloading)")
                # Check which device the model is primarily on
                try:
                    first_param_device = next(self.model.parameters()).device
                    logger.info(f"First parameter device: {first_param_device}")
                except:
                    pass
            else:
                # CPU loading
                self.model = AutoModelForCausalLM.from_pretrained(
                    self.model_name,
                    cache_dir=self.cache_dir,
                    device_map=None,
                    quantization_config=quantization_config,
                    trust_remote_code=True,
                    torch_dtype=torch.float32
                )
                self.model = self.model.to(self.device)
            
            self.model.eval()  # Set to evaluation mode
            
            logger.info(f"✅ Theia model loaded successfully on {self.device}")
            
        except Exception as e:
            logger.error(f"❌ Failed to load Theia model: {e}")
            raise RuntimeError(
                f"CRITICAL: Theia model failed to load from HuggingFace source. "
                f"Model: {self.model_name}. Error: {str(e)}. "
                f"Theia model is REQUIRED - cannot proceed without it."
            )
    
    def probe_causal_relationship(self,
                                  event: str,
                                  metric: str,
                                  context: Optional[str] = None) -> Dict[str, Any]:
        """
        Probe Theia for causal relationship between event and metric
        
        Args:
            event: Event type (e.g., "Fed Rate Hike", "Bitcoin Halving")
            metric: On-chain metric (e.g., "Exchange Outflow", "Active Addresses")
            context: Optional additional context
            
        Returns:
            Dictionary with:
            - exists: bool - Does the relationship exist?
            - direction: str - "positive", "negative", or "unknown"
            - monotonic: bool - Is the effect monotonic?
            - confidence: float - Confidence score [0, 1]
            - explanation: str - Natural language explanation
        """
        if self.model is None:
            # REQUIRE Theia model - no fallbacks
            raise RuntimeError(
                f"Theia model is not loaded. Cannot probe causal relationship for {event} → {metric}. "
                f"Please ensure Theia model is loaded from HuggingFace source."
            )
        
        # Construct probing prompt
        prompt = self._construct_causal_prompt(event, metric, context)
        
        try:
            # Tokenize and generate
            inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
            inputs = {k: v.to(self.device) for k, v in inputs.items()}
            
            # Verify inputs are on correct device
            if self.device == "cuda":
                logger.debug(f"Inputs moved to GPU: {next(iter(inputs.values())).device}")
                logger.debug(f"Model device: {next(self.model.parameters()).device}")
            
            with torch.no_grad():
                # Optimize for GPU: use faster generation settings
                if self.device == "cuda":
                    # GPU-optimized: faster generation with sampling
                    logger.debug(f"Using GPU for inference: {torch.cuda.get_device_name(0)}")
                    outputs = self.model.generate(
                        **inputs,
                        max_new_tokens=256,  # More tokens on GPU
                        temperature=0.7,  # Sampling for diversity
                        do_sample=True,  # Sampling is fast on GPU
                        top_p=0.9,  # Nucleus sampling
                        pad_token_id=self.tokenizer.eos_token_id,
                        num_beams=1  # Single beam for speed on GPU
                    )
                else:
                    # CPU-optimized: greedy decoding
                    outputs = self.model.generate(
                        **inputs,
                        max_new_tokens=128,  # Fewer tokens on CPU
                        temperature=None,  # Greedy on CPU
                        do_sample=False,  # Greedy decoding on CPU
                        pad_token_id=self.tokenizer.eos_token_id,
                        num_beams=1  # Single beam for speed
                    )
            
            # Decode response
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Extract structured information from response
            result = self._parse_causal_response(response, event, metric)
            
            return result
            
        except Exception as e:
            logger.error(f"Error probing causal relationship: {e}")
            return {
                'exists': False,
                'direction': 'unknown',
                'monotonic': False,
                'confidence': 0.0,
                'explanation': f"Error: {str(e)}"
            }
    
    def _construct_causal_prompt(self, event: str, metric: str, context: Optional[str]) -> str:
        """Construct a systematic causal probing prompt"""
        base_prompt = """You are an expert in cryptocurrency market analysis and causal relationships.

Analyze the causal relationship between the following event and on-chain metric:

Event: {event}
On-chain Metric: {metric}
{context}

Please answer the following questions:
1. Does {event} have any causal effect on {metric}? (Yes/No)
2. If yes, is the effect positive (increases {metric}) or negative (decreases {metric})?
3. Is the effect monotonic? (i.e., larger {event} → larger effect on {metric})
4. What is your confidence level? (High/Medium/Low)
5. Provide a brief explanation of the causal mechanism.

Format your response as:
EXISTS: [Yes/No]
DIRECTION: [positive/negative/unknown]
MONOTONIC: [Yes/No]
CONFIDENCE: [High/Medium/Low]
EXPLANATION: [your explanation]
"""
        
        context_str = f"Context: {context}\n" if context else ""
        return base_prompt.format(event=event, metric=metric, context=context_str)
    
    def _parse_causal_response(self, response: str, event: str, metric: str) -> Dict[str, Any]:
        """Parse Theia's response into structured format"""
        result = {
            'exists': False,
            'direction': 'unknown',
            'monotonic': False,
            'confidence': 0.5,
            'explanation': response
        }
        
        response_lower = response.lower()
        
        # Check existence
        if 'exists: yes' in response_lower or 'yes' in response_lower[:100]:
            result['exists'] = True
        elif 'exists: no' in response_lower or 'no causal' in response_lower:
            result['exists'] = False
            return result
        
        # Check direction
        if 'direction: positive' in response_lower or 'positive effect' in response_lower:
            result['direction'] = 'positive'
        elif 'direction: negative' in response_lower or 'negative effect' in response_lower:
            result['direction'] = 'negative'
        
        # Check monotonicity
        if 'monotonic: yes' in response_lower or 'monotonic' in response_lower:
            result['monotonic'] = True
        
        # Check confidence
        if 'confidence: high' in response_lower:
            result['confidence'] = 0.9
        elif 'confidence: medium' in response_lower:
            result['confidence'] = 0.7
        elif 'confidence: low' in response_lower:
            result['confidence'] = 0.5
        
        return result
    
    def _mock_probe_response(self, event: str, metric: str) -> Dict[str, Any]:
        """Mock response for testing without model"""
        # Simple heuristics for common relationships
        mock_knowledge = {
            ('fed rate hike', 'exchange outflow'): {
                'exists': True, 'direction': 'positive', 'monotonic': True, 'confidence': 0.85
            },
            ('bitcoin halving', 'hash rate'): {
                'exists': True, 'direction': 'positive', 'monotonic': True, 'confidence': 0.9
            },
            ('regulatory news', 'active addresses'): {
                'exists': True, 'direction': 'negative', 'monotonic': False, 'confidence': 0.75
            }
        }
        
        key = (event.lower(), metric.lower())
        if key in mock_knowledge:
            kb = mock_knowledge[key]
            return {
                'exists': kb['exists'],
                'direction': kb['direction'],
                'monotonic': kb['monotonic'],
                'confidence': kb['confidence'],
                'explanation': f"Mock: {event} → {metric} ({kb['direction']})"
            }
        
        return {
            'exists': False,
            'direction': 'unknown',
            'monotonic': False,
            'confidence': 0.0,
            'explanation': f"Mock: No known relationship between {event} and {metric}"
        }
    
    def batch_probe_relationships(self,
                                   event_metric_pairs: List[Tuple[str, str]],
                                   context: Optional[str] = None) -> Dict[Tuple[str, str], Dict[str, Any]]:
        """
        Probe multiple causal relationships in batch
        
        Args:
            event_metric_pairs: List of (event, metric) tuples
            context: Optional shared context
            
        Returns:
            Dictionary mapping (event, metric) -> probe result
        """
        results = {}
        total = len(event_metric_pairs)
        device_info = f"on {self.device.upper()}" if self.device == "cuda" else "on CPU (slower)"
        logger.info(f"Probing {total} relationships {device_info}...")
        if self.device == "cuda":
            logger.info(f"  Using GPU: {torch.cuda.get_device_name(0)} for faster inference")
        
        for idx, (event, metric) in enumerate(event_metric_pairs, 1):
            logger.info(f"  [{idx}/{total}] Probing: {event} -> {metric}")
            start_time = datetime.now()
            
            results[(event, metric)] = self.probe_causal_relationship(event, metric, context)
            
            elapsed = (datetime.now() - start_time).total_seconds()
            remaining = (total - idx) * (elapsed / idx) if idx > 0 else 0
            logger.info(f"      Completed in {elapsed:.1f}s | Est. remaining: {remaining/60:.1f} min")
        
        return results
    
    def extract_knowledge_graph(self,
                                events: List[str],
                                metrics: List[str],
                                context: Optional[str] = None) -> Dict[str, Any]:
        """
        Extract complete knowledge graph from Theia
        
        Args:
            events: List of event types to analyze
            metrics: List of on-chain metrics to analyze
            context: Optional context
            
        Returns:
            Knowledge graph with all discovered relationships
        """
        logger.info(f"Extracting knowledge graph: {len(events)} events × {len(metrics)} metrics")
        
        # Create all pairs
        pairs = [(e, m) for e in events for m in metrics]
        
        # Probe all relationships
        results = self.batch_probe_relationships(pairs, context)
        
        # Structure as knowledge graph
        knowledge_graph = {
            'events': events,
            'metrics': metrics,
            'relationships': {},
            'summary': {
                'total_pairs': len(pairs),
                'existing_relationships': sum(1 for r in results.values() if r['exists']),
                'positive_effects': sum(1 for r in results.values() if r.get('direction') == 'positive'),
                'negative_effects': sum(1 for r in results.values() if r.get('direction') == 'negative'),
                'monotonic_effects': sum(1 for r in results.values() if r.get('monotonic', False))
            }
        }
        
        # Store relationships
        for (event, metric), result in results.items():
            if result['exists']:
                knowledge_graph['relationships'][(event, metric)] = result
        
        logger.info(f"✅ Extracted {knowledge_graph['summary']['existing_relationships']} relationships")
        
        return knowledge_graph

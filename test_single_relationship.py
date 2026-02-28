"""
Test Single Relationship Probing with Theia on GPU
This probes just one relationship to verify the system works
"""

import torch
import logging
import sys
from datetime import datetime

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

print("="*80)
print("TESTING SINGLE RELATIONSHIP PROBING WITH THEIA")
print("="*80)
print()

# Check GPU
if torch.cuda.is_available():
    device = "cuda"
    gpu_name = torch.cuda.get_device_name(0)
    print(f"[OK] GPU Available: {gpu_name}")
    print(f"[OK] Using GPU for faster inference")
else:
    device = "cpu"
    print("[INFO] No GPU - using CPU (will be slower)")
print()

# Import Theia
print("Loading Theia system...")
try:
    from theia_integration import TheiaKnowledgeExtractor
    
    print(f"Initializing Theia on {device}...")
    print("(This may take a minute to load the model on first run)")
    print()
    
    # Initialize Theia (disable 8-bit on Windows)
    theia = TheiaKnowledgeExtractor(
        model_name="Chainbase-Labs/Theia-Llama-3.1-8B-v1",
        device=device,
        load_in_8bit=False  # Disable 8-bit on Windows
    )
    
    print("[OK] Theia model loaded successfully!")
    print()
    
    # Probe one relationship
    print("="*80)
    print("PROBING SINGLE RELATIONSHIP")
    print("="*80)
    print()
    
    event = "fed_rate_hike"
    metric = "exchange_netflow"
    
    print(f"Event: {event}")
    print(f"Metric: {metric}")
    print()
    print("Probing relationship...")
    print("(This may take 10-30 seconds on GPU, longer on CPU)")
    print()
    
    start_time = datetime.now()
    
    # Probe the relationship
    result = theia.probe_causal_relationship(
        event=event,
        metric=metric,
        context="Cryptocurrency market analysis"
    )
    
    elapsed = (datetime.now() - start_time).total_seconds()
    
    print("="*80)
    print("RESULT")
    print("="*80)
    print()
    print(f"Relationship: {event} → {metric}")
    print(f"Time taken: {elapsed:.1f} seconds")
    print()
    print("Details:")
    print(f"  Exists: {result.get('exists', 'N/A')}")
    print(f"  Direction: {result.get('direction', 'N/A')}")
    print(f"  Monotonic: {result.get('monotonic', 'N/A')}")
    print(f"  Confidence: {result.get('confidence', 0.0):.2%}")
    print()
    print("Explanation:")
    print(f"  {result.get('explanation', 'N/A')}")
    print()
    print("="*80)
    print("[SUCCESS] Single relationship probed successfully!")
    print("="*80)
    
except Exception as e:
    print(f"[ERROR] Failed to probe relationship: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

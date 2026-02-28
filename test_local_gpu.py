"""
Test Local GPU Availability
This checks if you have local GPU available for fast processing
"""

import torch
import sys

print("="*80)
print("CHECKING GPU AVAILABILITY")
print("="*80)
print()

# Check local GPU
if torch.cuda.is_available():
    gpu_name = torch.cuda.get_device_name(0)
    gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1e9
    
    print("[OK] Local GPU Detected!")
    print(f"  GPU: {gpu_name}")
    print(f"  Memory: {gpu_memory:.1f} GB")
    print()
    print("[INFO] You have a local GPU!")
    print("[INFO] You can run files locally with GPU acceleration!")
    print()
    
    # Test GPU
    print("Testing GPU computation...")
    x = torch.randn(1000, 1000).cuda()
    y = torch.randn(1000, 1000).cuda()
    z = torch.matmul(x, y)
    print(f"[OK] GPU computation successful! Shape: {z.shape}")
    
else:
    print("[INFO] No local GPU detected")
    print()
    print("[INFO] Options for GPU access:")
    print("  1. Local GPU: Install NVIDIA drivers and CUDA")
    print("  2. Cloud GPU: Use RunPod, Vast.ai, or similar services")
    print("  3. Run on CPU: Slower but works (device='cpu')")
    print()

print("="*80)

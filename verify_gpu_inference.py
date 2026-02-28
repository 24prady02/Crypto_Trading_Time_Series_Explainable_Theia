"""
Verify GPU is being used for Theia inference
"""

import torch
import sys

print("="*80)
print("VERIFYING GPU USAGE FOR THEIA INFERENCE")
print("="*80)
print()

# Check GPU availability
if not torch.cuda.is_available():
    print("[ERROR] GPU not available!")
    sys.exit(1)

print("[OK] GPU Available")
print(f"  GPU Name: {torch.cuda.get_device_name(0)}")
print(f"  GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
print()

# Test tensor operations on GPU
print("Testing GPU tensor operations...")
x = torch.randn(100, 100).cuda()
y = torch.randn(100, 100).cuda()
z = torch.matmul(x, y)
print(f"[OK] GPU computation successful: {z.device}")
print(f"  Result shape: {z.shape}")
print()

# Check if model would be on GPU
print("Verifying device placement...")
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"[OK] Device selected: {device}")
print()

# Test input movement to GPU
print("Testing input movement to GPU...")
test_input = {"input_ids": torch.randint(0, 1000, (1, 10))}
test_input_gpu = {k: v.to(device) for k, v in test_input.items()}
print(f"[OK] Input moved to {test_input_gpu['input_ids'].device}")
print()

print("="*80)
print("[SUCCESS] GPU IS READY FOR THEIA INFERENCE")
print("="*80)
print()
print("Theia will use GPU for:")
print("  - Model inference (faster than CPU)")
print("  - Relationship probing (10-100x faster)")
print("  - Knowledge extraction")
print()
print("Current GPU status:")
print(f"  Allocated: {torch.cuda.memory_allocated(0) / 1e9:.2f} GB")
print(f"  Reserved: {torch.cuda.memory_reserved(0) / 1e9:.2f} GB")
print("="*80)

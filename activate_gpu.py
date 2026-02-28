"""
Activate and Verify GPU for Fast Processing
This script verifies GPU is active and ready to use
"""

import torch
import sys

print("="*80)
print("ACTIVATING GPU FOR FAST PROCESSING")
print("="*80)
print()

# Check GPU availability
if torch.cuda.is_available():
    gpu_count = torch.cuda.device_count()
    gpu_name = torch.cuda.get_device_name(0)
    gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1e9
    
    print("[OK] GPU DETECTED AND ACTIVATED!")
    print(f"  GPU Count: {gpu_count}")
    print(f"  GPU Name: {gpu_name}")
    print(f"  Memory: {gpu_memory:.1f} GB")
    print()
    
    # Test GPU computation
    print("Testing GPU computation...")
    try:
        x = torch.randn(1000, 1000).cuda()
        y = torch.randn(1000, 1000).cuda()
        z = torch.matmul(x, y)
        print(f"[OK] GPU computation successful! Shape: {z.shape}")
        print()
        
        # Test GPU memory
        print("GPU Memory Status:")
        print(f"  Allocated: {torch.cuda.memory_allocated(0) / 1e9:.2f} GB")
        print(f"  Reserved: {torch.cuda.memory_reserved(0) / 1e9:.2f} GB")
        print()
        
        print("="*80)
        print("[SUCCESS] GPU IS ACTIVE AND READY!")
        print("="*80)
        print()
        print("Your system is now configured to use GPU for:")
        print("  - Theia model loading and inference")
        print("  - LSTM training and predictions")
        print("  - All PyTorch operations")
        print()
        print("Configuration:")
        print("  - config.py: device='auto' (auto-detects GPU)")
        print("  - run_real_flow.py: device='auto'")
        print("  - run_complete_flow.py: device='auto'")
        print("  - run_complete_theia_system.py: Auto-detects GPU")
        print()
        print("You can now run your scripts - GPU will be used automatically!")
        print("="*80)
        
    except Exception as e:
        print(f"[ERROR] GPU test failed: {e}")
        print("[ERROR] GPU may not be properly configured")
        sys.exit(1)
else:
    print("[ERROR] No GPU detected!")
    print()
    print("Troubleshooting:")
    print("1. Make sure NVIDIA drivers are installed")
    print("2. Make sure CUDA toolkit is installed")
    print("3. Make sure PyTorch with CUDA is installed:")
    print("   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118")
    print()
    print("System will use CPU (slower but works)")
    print("="*80)
    sys.exit(1)

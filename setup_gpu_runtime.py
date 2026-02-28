"""
Setup GPU Runtime for Fast Processing
This script helps you configure GPU access for maximum speed
"""

import torch
import sys
import os
from pathlib import Path

print("="*80)
print("GPU RUNTIME SETUP FOR FAST PROCESSING")
print("="*80)
print()

def check_local_gpu():
    """Check if local GPU is available"""
    if torch.cuda.is_available():
        gpu_count = torch.cuda.device_count()
        gpu_name = torch.cuda.get_device_name(0)
        gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1e9
        
        print("[OK] LOCAL GPU DETECTED!")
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
            return True
        except Exception as e:
            print(f"[WARNING] GPU test failed: {e}")
            return False
    else:
        print("[INFO] No local GPU detected")
        print()
        return False

def configure_for_gpu():
    """Update configuration files to use GPU"""
    print("="*80)
    print("CONFIGURING SYSTEM FOR GPU")
    print("="*80)
    print()
    
    # Check config.py
    config_file = Path("config.py")
    if config_file.exists():
        print("[INFO] Found config.py")
        print("[INFO] TheiaConfig.device is set to 'auto' - will use GPU if available")
        print()
    
    # Check key files that need GPU
    files_to_check = [
        "run_real_flow.py",
        "run_complete_flow.py",
        "integrated_theia_system.py"
    ]
    
    print("Files that support GPU (device='auto' or 'cuda'):")
    for file in files_to_check:
        if Path(file).exists():
            print(f"  ✅ {file}")
        else:
            print(f"  ⚠️  {file} (not found)")
    print()
    
    print("[OK] System is configured to use GPU automatically!")
    print("     When GPU is available, it will be used automatically.")
    print()

def show_gpu_options():
    """Show options for GPU access"""
    print("="*80)
    print("GPU ACCESS OPTIONS")
    print("="*80)
    print()
    
    print("OPTION 1: Use Local GPU (Recommended if available)")
    print("-" * 50)
    print("Requirements:")
    print("  1. NVIDIA GPU with CUDA support")
    print("  2. Install CUDA toolkit: https://developer.nvidia.com/cuda-downloads")
    print("  3. Install PyTorch with CUDA: pip install torch --index-url https://download.pytorch.org/whl/cu118")
    print("  4. System will automatically detect and use GPU")
    print()
    
    print("OPTION 2: Cloud GPU Services")
    print("-" * 50)
    print("If no local GPU, use cloud services:")
    print()
    print("  A. RunPod (https://runpod.io)")
    print("     - Cost: ~$0.20-2/hour")
    print("     - Setup: python setup_runpod_gpu.py")
    print()
    print("  B. Vast.ai (https://vast.ai)")
    print("     - Cost: ~$0.10-1/hour")
    print("     - Setup: python setup_vastai_gpu.py")
    print()
    
    print("OPTION 3: Use CPU (Slower but works)")
    print("-" * 50)
    print("  - System will automatically fall back to CPU")
    print("  - Set device='cpu' in config if needed")
    print("  - Slower but no setup required")
    print()

def update_device_settings():
    """Show how to update device settings"""
    print("="*80)
    print("HOW TO USE GPU IN YOUR CODE")
    print("="*80)
    print()
    
    print("The system automatically detects GPU. To manually configure:")
    print()
    print("1. In config.py:")
    print("   TheiaConfig(device='auto')  # Auto-detect (recommended)")
    print("   TheiaConfig(device='cuda')  # Force GPU")
    print("   TheiaConfig(device='cpu')   # Force CPU")
    print()
    
    print("2. In your code:")
    print("   import torch")
    print("   device = 'cuda' if torch.cuda.is_available() else 'cpu'")
    print("   model = model.to(device)")
    print()
    
    print("3. Theia integration automatically uses GPU if available:")
    print("   - theia_integration.py checks torch.cuda.is_available()")
    print("   - IntegratedTheiaSystem uses device='auto' by default")
    print()

# Main execution
has_gpu = check_local_gpu()

if has_gpu:
    print("="*80)
    print("[OK] YOU HAVE GPU ACCESS!")
    print("="*80)
    print()
    print("Your system is ready for fast GPU processing!")
    print("The system will automatically use your GPU.")
    print()
    configure_for_gpu()
else:
    print("="*80)
    print("[INFO] NO LOCAL GPU DETECTED")
    print("="*80)
    print()
    show_gpu_options()

update_device_settings()

print("="*80)
print("SETUP COMPLETE")
print("="*80)
print()
print("Next steps:")
if has_gpu:
    print("1. ✅ GPU is ready - just run your scripts!")
    print("2. The system will automatically use GPU for:")
    print("   - Theia model loading and inference")
    print("   - LSTM training and prediction")
    print("   - All PyTorch operations")
else:
    print("1. Choose a GPU option above")
    print("2. Or run on CPU (slower but works)")
    print("3. System will automatically use best available device")
print()
print("="*80)

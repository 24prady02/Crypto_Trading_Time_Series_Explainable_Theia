"""
Check Local GPU Availability
Run this to see what GPU you have locally
"""

import subprocess
import sys

print("="*80)
print("CHECKING LOCAL GPU")
print("="*80)
print()

# Check if nvidia-smi is available
try:
    result = subprocess.run(['nvidia-smi'], capture_output=True, text=True, timeout=5)
    if result.returncode == 0:
        print("✅ NVIDIA GPU Detected!")
        print()
        print(result.stdout)
        print()
        
        # Try to check GPU name
        if 'A100' in result.stdout:
            print("🎉 You have an A100 GPU!")
        elif 'RTX' in result.stdout or 'GTX' in result.stdout:
            print("✅ You have an NVIDIA GPU (not A100)")
        else:
            print("✅ You have an NVIDIA GPU")
    else:
        print("❌ nvidia-smi failed")
        print(result.stderr)
except FileNotFoundError:
    print("❌ nvidia-smi not found")
    print("   This means:")
    print("   • No NVIDIA GPU installed")
    print("   • Or NVIDIA drivers not installed")
except subprocess.TimeoutExpired:
    print("⚠️  nvidia-smi timed out")
except Exception as e:
    print(f"❌ Error: {e}")

print()
print("="*80)
print("PYTORCH GPU CHECK")
print("="*80)
print()

# Check PyTorch CUDA
try:
    import torch
    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    
    if torch.cuda.is_available():
        print(f"CUDA version: {torch.version.cuda}")
        print(f"Number of GPUs: {torch.cuda.device_count()}")
        for i in range(torch.cuda.device_count()):
            print(f"GPU {i}: {torch.cuda.get_device_name(i)}")
            print(f"  Memory: {torch.cuda.get_device_properties(i).total_memory / 1e9:.1f} GB")
        
        if 'A100' in torch.cuda.get_device_name(0):
            print("\n🎉 You have an A100 GPU locally!")
        else:
            print(f"\n✅ You have: {torch.cuda.get_device_name(0)}")
    else:
        print("❌ CUDA not available")
        print("   No GPU detected by PyTorch")
except ImportError:
    print("⚠️  PyTorch not installed")
    print("   Install with: pip install torch")
except Exception as e:
    print(f"❌ Error: {e}")

print()
print("="*80)
print("SUMMARY")
print("="*80)
print()
print("If you see A100 above → You have A100 locally!")
print("If not → You need to use Colab or cloud GPU")
print("="*80)

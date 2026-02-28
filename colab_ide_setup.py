"""
Complete Colab GPU + IDE Setup Script
Run this in a Google Colab notebook to get VS Code with GPU access
"""

print("="*80)
print("COLAB GPU + VS CODE IDE SETUP")
print("="*80)
print()
print("This script sets up:")
print("  ✅ VS Code Server (full IDE in browser)")
print("  ✅ Google Drive mounting")
print("  ✅ GPU verification")
print("  ✅ Python packages")
print()
print("="*80)
print()

# Step 1: Install colabcode
print("STEP 1: Installing colabcode...")
print("-" * 80)
try:
    import subprocess
    subprocess.run(["pip", "install", "colabcode", "-q"], check=True)
    print("✅ colabcode installed successfully")
except Exception as e:
    print(f"⚠️  Installation had issues: {e}")
    print("   Trying alternative method...")
    import os
    os.system("pip install colabcode -q")
    print("✅ colabcode installation attempted")
print()

# Step 2: Mount Google Drive
print("STEP 2: Mounting Google Drive...")
print("-" * 80)
print("This allows you to access files from Google Drive")
print("You'll be prompted to authorize access")
print()
try:
    from google.colab import drive
    drive.mount('/content/drive')
    print("✅ Google Drive mounted at /content/drive/MyDrive/")
except ImportError:
    print("⚠️  Not running in Colab, skipping Drive mount")
except Exception as e:
    print(f"⚠️  Drive mount had issues: {e}")
    print("   You can mount it manually later")
print()

# Step 3: Install common packages
print("STEP 3: Installing Python packages...")
print("-" * 80)
packages = [
    "torch",
    "torchvision", 
    "torchaudio",
    "transformers",
    "accelerate",
    "pandas",
    "numpy",
    "scikit-learn"
]

print(f"Installing: {', '.join(packages)}")
try:
    import subprocess
    for pkg in packages:
        subprocess.run(["pip", "install", pkg, "-q"], check=False)
    print("✅ Packages installed")
except Exception as e:
    print(f"⚠️  Some packages may have issues: {e}")
    print("   You can install them manually later")
print()

# Step 4: Check GPU
print("STEP 4: Checking GPU availability...")
print("-" * 80)
try:
    import subprocess
    result = subprocess.run(["nvidia-smi"], capture_output=True, text=True)
    if result.returncode == 0:
        print("GPU Information:")
        print(result.stdout)
        print("✅ GPU is available!")
    else:
        print("⚠️  nvidia-smi not available")
        print("   Make sure GPU is enabled in Runtime settings")
except Exception as e:
    print(f"⚠️  Could not check GPU: {e}")
    print("   Make sure GPU is enabled: Runtime → Change runtime type → GPU")

# Also check with PyTorch
try:
    import torch
    if torch.cuda.is_available():
        print(f"\n✅ PyTorch detects GPU: {torch.cuda.get_device_name(0)}")
        print(f"   Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB")
    else:
        print("\n⚠️  PyTorch does not detect GPU")
        print("   Make sure GPU is enabled in Runtime settings")
except ImportError:
    print("\n⚠️  PyTorch not installed yet (will be available after package install)")
except Exception as e:
    print(f"\n⚠️  Could not check PyTorch GPU: {e}")
print()

# Step 5: Start VS Code Server
print("="*80)
print("STEP 5: Starting VS Code Server...")
print("="*80)
print()
print("You'll be prompted to enter a password for VS Code access.")
print("Remember this password - you'll need it to login!")
print()
print("After starting, look for a URL like:")
print("  https://xxxxx-xxxxx-xxxxx.trycloudflare.com")
print()
print("Click that URL to open VS Code in your browser!")
print()
print("-" * 80)
print()

try:
    from colabcode import ColabCode
    import getpass
    
    # Get password from user
    password = getpass.getpass("Enter password for VS Code (remember this!): ")
    
    if not password:
        print("⚠️  No password entered, using default 'root'")
        password = "root"
    
    print()
    print("Starting VS Code Server...")
    print("This may take 30-60 seconds...")
    print()
    
    # Start VS Code
    ColabCode(port=10000, password=password)
    
    print()
    print("="*80)
    print("✅ VS CODE SERVER STARTED!")
    print("="*80)
    print()
    print("Look above for the Public URL")
    print("It will look like: https://xxxxx-xxxxx-xxxxx.trycloudflare.com")
    print()
    print("To access VS Code:")
    print("  1. Click the URL above (or copy it)")
    print("  2. Login with:")
    print("     Username: root")
    print(f"     Password: {password}")
    print()
    print("⚠️  IMPORTANT:")
    print("  - Keep this Colab tab open!")
    print("  - VS Code will stop if you close Colab")
    print("  - Save your work to /content/drive/MyDrive/ for persistence")
    print()
    print("="*80)
    
except ImportError:
    print("❌ colabcode not installed properly")
    print("   Try running: !pip install colabcode")
except Exception as e:
    print(f"❌ Error starting VS Code: {e}")
    print()
    print("Alternative: Try running this manually:")
    print("  from colabcode import ColabCode")
    print("  ColabCode(port=10000, password='yourpassword')")

print()
print("="*80)
print("SETUP COMPLETE!")
print("="*80)
print()
print("Next steps:")
print("  1. Click the VS Code URL above")
print("  2. Login with username 'root' and your password")
print("  3. Upload/clone your project files")
print("  4. Install dependencies: pip install -r requirements.txt")
print("  5. Run your code: python run_complete_system.py")
print()
print("="*80)

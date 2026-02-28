# How to Access GPU Runtime for Fast Processing

## Current Status
- ❌ No local GPU detected on your system
- ✅ System is configured to automatically use GPU when available

---

## 🚀 **OPTION 1: Cloud GPU Services (Recommended)**

### **A. RunPod (Easiest & Most Reliable)**

**Step 1: Sign Up**
1. Go to: https://runpod.io
2. Click "Sign Up" (free account)
3. Add payment method (pay only when using)

**Step 2: Create GPU Pod**
1. Click **"Pods"** → **"Create Pod"**
2. Select GPU type:
   - **RTX 3090** (~$0.20/hour) - Best value
   - **A100** (~$1-2/hour) - Fastest
   - **T4** (~$0.30/hour) - Cheapest
3. Select template: **"PyTorch"** or **"Jupyter"**
4. Click **"Deploy"**

**Step 3: Get Connection**
1. Wait for pod to start (1-2 minutes)
2. Click **"Connect"** on your pod
3. You'll see connection details

**Step 4: Use GPU**
1. Open any Python file (e.g., `run_complete_theia_system.py`)
2. Run your code → **Uses GPU automatically!**

**Cost:** ~$0.20-2/hour (only pay when pod is running)
**Free Credit:** Usually $10-20 for new users

---

### **B. Vast.ai (Cheapest Option)**

**Step 1: Sign Up**
1. Go to: https://vast.ai
2. Sign up (free)
3. Add payment method

**Step 2: Rent GPU**
1. Click **"Create"** → **"Instance"**
2. Search filters:
   - GPU: RTX 3090, A100, or T4
   - Sort by: **Price (lowest first)**
3. Select instance (usually $0.10-1/hour)
4. Click **"Rent"**

**Step 3: Get Connection**
1. Wait for instance to start
2. You'll see connection details

**Step 4: Use GPU**
1. Open any Python file
2. Run your code → **Uses GPU automatically!**

**Cost:** ~$0.10-1/hour (very cheap!)

---

## 🖥️ **OPTION 2: Local GPU (If You Have NVIDIA GPU)**

If you have an NVIDIA GPU but it's not detected:

**Step 1: Install CUDA Toolkit**
1. Download: https://developer.nvidia.com/cuda-downloads
2. Install CUDA 11.8 or 12.1
3. Restart computer

**Step 2: Install PyTorch with CUDA**
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

**Step 3: Verify GPU**
```bash
python test_local_gpu.py
```

**Step 4: System will auto-detect GPU**
- No configuration needed!
- System uses GPU automatically when available

---

## ⚙️ **OPTION 3: Use CPU (No Setup Required)**

If you don't want to set up GPU:

**The system automatically uses CPU:**
- No configuration needed
- Just run your scripts normally
- Slower but works perfectly

**To force CPU mode:**
```python
# In config.py or your code
device = 'cpu'
```

---

## 📝 **How Your Code Uses GPU**

Your system is **already configured** to use GPU automatically:

1. **Theia Integration** (`theia_integration.py`):
   - Automatically checks `torch.cuda.is_available()`
   - Uses GPU if available, CPU otherwise

2. **Config** (`config.py`):
   - `TheiaConfig(device='auto')` - Auto-detects GPU
   - Change to `device='cuda'` to force GPU
   - Change to `device='cpu'` to force CPU

3. **All PyTorch operations**:
   - Automatically use GPU when available
   - No code changes needed!

---

## ✅ **Quick Start Guide**

**Fastest way to get GPU:**

1. **Sign up for RunPod** (5 minutes)
   - https://runpod.io
   - Get free credit

2. **Create a pod** (2 minutes)
   - Select RTX 3090
   - Choose PyTorch template
   - Deploy

3. **Run your code!** (1 minute)
   - Open Python file
   - Run → GPU automatically used!

**Total time: ~10 minutes**
**Cost: ~$0.20/hour (only when using)**

---

## 🔍 **Verify GPU is Working**

After connecting to cloud GPU, run:

```bash
python test_local_gpu.py
```

You should see:
```
[OK] Local GPU Detected!
  GPU: RTX 3090 (or A100, T4, etc.)
  Memory: 24.0 GB
[OK] GPU computation successful!
```

---

## 💡 **Tips**

1. **Stop GPU when not using** - Saves money
2. **Use RTX 3090** - Best balance of speed and cost
3. **System auto-detects GPU** - No code changes needed
4. **CPU fallback works** - System works on CPU too (slower)

---

## 🆘 **Need Help?**

- **RunPod setup:** `python setup_runpod_gpu.py`
- **Vast.ai setup:** `python setup_vastai_gpu.py`
- **Test GPU:** `python test_local_gpu.py`
- **Full setup:** `python setup_gpu_runtime.py`

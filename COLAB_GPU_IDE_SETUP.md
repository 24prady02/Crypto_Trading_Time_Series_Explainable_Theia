# Access Colab GPU with Full IDE Environment

## 🎯 What You Get

✅ **Colab GPU** (T4, V100, or A100)  
✅ **Full VS Code/Cursor-like IDE** in your browser  
✅ **No SSH tunneling needed**  
✅ **Direct file access**  
✅ **Terminal access**  
✅ **Extension support**  

---

## 🚀 Quick Setup (5 Minutes)

### Step 1: Open Google Colab

1. Go to: https://colab.research.google.com
2. Create a new notebook
3. **Enable GPU:**
   - Runtime → Change runtime type
   - Hardware accelerator: **GPU** (or **TPU**)
   - Save

### Step 2: Install and Run colabcode

**Copy and paste this into a Colab cell:**

```python
!pip install colabcode -q

from colabcode import ColabCode
import getpass

# Set your password for VS Code access
password = getpass.getpass("Enter a password for VS Code: ")

# Start VS Code Server
ColabCode(port=10000, password=password)
```

**Run the cell!**

### Step 3: Access VS Code

1. After running, you'll see output like:
   ```
   Public URL: https://xxxxx-xxxxx-xxxxx.trycloudflare.com
   ```

2. **Click the URL** or copy it to your browser

3. **Login:**
   - Username: `root`
   - Password: (the password you entered)

4. **You now have VS Code in your browser with Colab GPU!** 🎉

---

## 📁 Working with Your Files

### Option 1: Upload Files to Colab

1. In VS Code, click the **folder icon** (left sidebar)
2. Click **"Upload"**
3. Select your files
4. They're now in `/content/` directory

### Option 2: Mount Google Drive

**Add this to a Colab cell:**

```python
from google.colab import drive
drive.mount('/content/drive')
```

Now your Google Drive is at `/content/drive/MyDrive/`

### Option 3: Clone from GitHub

**In VS Code terminal:**

```bash
cd /content
git clone https://github.com/yourusername/yourrepo.git
cd yourrepo
```

---

## 💻 Using GPU in VS Code

### Check GPU Availability

**In VS Code terminal, run:**

```bash
nvidia-smi
```

You should see your GPU (T4, V100, or A100)

### Run Python with GPU

**Create a test file `test_gpu.py`:**

```python
import torch

print(f"CUDA available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
    print(f"Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB")
```

**Run it:**
- Right-click → "Run Python File in Terminal"
- Or use terminal: `python test_gpu.py`

---

## 🔧 Full Setup Script

**Copy this complete setup into a Colab cell:**

```python
# ============================================
# COMPLETE COLAB GPU + IDE SETUP
# ============================================

print("="*60)
print("SETTING UP COLAB GPU + VS CODE IDE")
print("="*60)
print()

# Step 1: Install colabcode
print("Step 1: Installing colabcode...")
!pip install colabcode -q
print("✅ colabcode installed")
print()

# Step 2: Mount Google Drive (optional)
print("Step 2: Mounting Google Drive...")
from google.colab import drive
drive.mount('/content/drive')
print("✅ Google Drive mounted at /content/drive/MyDrive/")
print()

# Step 3: Install your dependencies
print("Step 3: Installing Python packages...")
!pip install torch torchvision torchaudio transformers accelerate -q
print("✅ Packages installed")
print()

# Step 4: Check GPU
print("Step 4: Checking GPU...")
!nvidia-smi
print()

# Step 5: Start VS Code Server
print("Step 5: Starting VS Code Server...")
print("="*60)
print("Setting up VS Code access...")
print("="*60)

from colabcode import ColabCode
import getpass

# Get password
password = getpass.getpass("Enter password for VS Code (remember this!): ")

# Start VS Code
ColabCode(port=10000, password=password)

print()
print("="*60)
print("✅ VS CODE SERVER STARTED!")
print("="*60)
print("Look for the Public URL above")
print("Click it to open VS Code in your browser")
print("Username: root")
print("Password: (the one you just entered)")
print("="*60)
```

---

## 🎨 VS Code Features Available

✅ **File Explorer** - Browse and edit files  
✅ **Terminal** - Full Linux terminal  
✅ **Extensions** - Install VS Code extensions  
✅ **Git** - Version control  
✅ **Debugger** - Debug Python code  
✅ **IntelliSense** - Code completion  
✅ **Multi-file editing** - Edit multiple files  
✅ **Search** - Search across files  

---

## 📝 Running Your Codebase

### Method 1: Upload Your Project

1. **Zip your project folder**
2. **In VS Code:**
   - Right-click in file explorer
   - Upload → Select your zip
   - Extract it

3. **Install dependencies:**
   ```bash
   cd /content/your-project
   pip install -r requirements.txt
   ```

4. **Run your code:**
   ```bash
   python run_complete_system.py
   ```

### Method 2: Clone from GitHub

```bash
cd /content
git clone https://github.com/yourusername/yourrepo.git
cd yourrepo
pip install -r requirements.txt
python run_complete_system.py
```

### Method 3: Use Google Drive

1. **Upload to Google Drive** (from your local machine)
2. **In Colab, mount drive** (already done in setup)
3. **Copy to workspace:**
   ```bash
   cp -r /content/drive/MyDrive/your-project /content/
   cd /content/your-project
   python run_complete_system.py
   ```

---

## 🔄 Keeping Files Persistent

### Option 1: Save to Google Drive

```python
# Save your work
!cp -r /content/your-project /content/drive/MyDrive/
```

### Option 2: Download Files

**In VS Code:**
- Right-click file → Download

### Option 3: Use Git

```bash
git add .
git commit -m "Save work"
git push
```

---

## ⚡ Pro Tips

### 1. Keep Colab Tab Open
- VS Code runs as long as Colab is active
- Don't close the Colab tab

### 2. Auto-save to Drive
```python
# Add this to your code
import shutil
import os

def save_to_drive():
    if os.path.exists('/content/drive'):
        shutil.copytree('/content/your-project', 
                       '/content/drive/MyDrive/your-project-backup',
                       dirs_exist_ok=True)
        print("✅ Saved to Google Drive")
```

### 3. Install Python Extensions
- In VS Code, go to Extensions
- Install: Python, Pylance, Jupyter

### 4. Use Terminal for Everything
- Full Linux terminal available
- Run any command: `pip`, `git`, `python`, etc.

---

## 🆘 Troubleshooting

### VS Code URL Not Working?
- Check Colab cell output for the correct URL
- Make sure Colab tab is still open
- Try restarting the ColabCode cell

### GPU Not Detected?
```python
import torch
print(torch.cuda.is_available())
```
- Make sure GPU is enabled in Runtime settings
- Restart runtime if needed

### Files Disappear?
- Colab resets `/content/` on restart
- Always save to `/content/drive/MyDrive/` for persistence

### Can't Install Packages?
```bash
# Use pip with --user flag
pip install --user package-name
```

---

## 📊 Comparison

| Feature | Colab Notebook | VS Code (colabcode) |
|---------|---------------|---------------------|
| GPU Access | ✅ | ✅ |
| IDE Experience | ❌ | ✅ |
| File Management | ⚠️ Limited | ✅ Full |
| Terminal | ⚠️ Limited | ✅ Full |
| Extensions | ❌ | ✅ |
| Multi-file Editing | ❌ | ✅ |
| Debugging | ⚠️ Basic | ✅ Full |

---

## ✅ Quick Start Checklist

- [ ] Open Google Colab
- [ ] Enable GPU in Runtime settings
- [ ] Run the setup script above
- [ ] Click the VS Code URL
- [ ] Login with password
- [ ] Upload/clone your project
- [ ] Install dependencies
- [ ] Run your code with GPU!

---

## 🎉 You're Done!

You now have:
- ✅ Colab GPU (T4/V100/A100)
- ✅ Full VS Code IDE in browser
- ✅ No SSH needed
- ✅ Direct file access
- ✅ Terminal access
- ✅ Extension support

**Just keep the Colab tab open and work in VS Code!** 🚀

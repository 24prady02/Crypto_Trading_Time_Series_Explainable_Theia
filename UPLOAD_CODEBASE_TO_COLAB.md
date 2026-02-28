# How to Upload Your Codebase to Colab

## 🎯 Your Options

You have **4 ways** to get your local codebase into Colab:

1. **GitHub** (Recommended) - Best for version control
2. **Direct Upload** - Fastest, no setup needed
3. **Google Drive** - Good for large files
4. **Git Push** - If you want to push current code first

---

## ✅ **Option 1: Upload to GitHub (Recommended)**

### Why GitHub?
- ✅ Version control
- ✅ Easy to update
- ✅ Shareable
- ✅ Free
- ✅ Easy to clone in Colab

### Step 1: Create GitHub Repository

1. Go to: https://github.com/new
2. Repository name: `Crypto_Trading_Time_Series_Explainable_Theia`
3. Make it **Private** (if you want)
4. Click **"Create repository"**

### Step 2: Push Your Code to GitHub

**In your local terminal (in this project folder):**

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Complete crypto trading system"

# Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/Crypto_Trading_Time_Series_Explainable_Theia.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 3: Clone in Colab

**In Colab VS Code terminal:**

```bash
cd /content
git clone https://github.com/YOUR_USERNAME/Crypto_Trading_Time_Series_Explainable_Theia.git
cd Crypto_Trading_Time_Series_Explainable_Theia
pip install -r requirements.txt
python run_complete_system.py
```

**Done!** ✅

---

## ✅ **Option 2: Direct Upload (Fastest)**

### Step 1: Zip Your Project

**On Windows:**
1. Right-click your project folder
2. Send to → Compressed (zipped) folder
3. This creates a `.zip` file

### Step 2: Upload in Colab VS Code

1. **In VS Code** (running in Colab):
   - Right-click in file explorer
   - Click **"Upload"**
   - Select your `.zip` file
   - Wait for upload

2. **Extract the zip:**
   ```bash
   cd /content
   unzip Crypto_Trading_Time_Series_Explainable_Theia.zip
   cd Crypto_Trading_Time_Series_Explainable_Theia
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run your code:**
   ```bash
   python run_complete_system.py
   ```

**Done!** ✅

---

## ✅ **Option 3: Google Drive (Best for Large Files)**

### Step 1: Upload to Google Drive

1. Go to: https://drive.google.com
2. Click **"New"** → **"Folder upload"**
3. Select your project folder
4. Wait for upload to complete

### Step 2: Mount Drive in Colab

**In Colab cell:**

```python
from google.colab import drive
drive.mount('/content/drive')
```

### Step 3: Copy to Workspace

**In VS Code terminal:**

```bash
# Copy from Drive to workspace
cp -r /content/drive/MyDrive/Crypto_Trading_Time_Series_Explainable_Theia /content/

# Go to project
cd /content/Crypto_Trading_Time_Series_Explainable_Theia

# Install dependencies
pip install -r requirements.txt

# Run
python run_complete_system.py
```

**Done!** ✅

---

## ✅ **Option 4: Push Current Code to GitHub First**

If your code isn't in GitHub yet, here's how to push it:

### Step 1: Check Git Status

```bash
# In your project folder
git status
```

### Step 2: If Not a Git Repo

```bash
# Initialize git
git init

# Create .gitignore (if needed)
echo "__pycache__/" >> .gitignore
echo "*.pyc" >> .gitignore
echo ".env" >> .gitignore
echo "models/" >> .gitignore
echo "logs/" >> .gitignore
echo "output/" >> .gitignore

# Add all files
git add .

# Commit
git commit -m "Initial commit"
```

### Step 3: Create GitHub Repo and Push

```bash
# Create repo on GitHub first (via web interface)
# Then:

git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git branch -M main
git push -u origin main
```

### Step 4: Clone in Colab

```bash
cd /content
git clone https://github.com/YOUR_USERNAME/REPO_NAME.git
cd REPO_NAME
pip install -r requirements.txt
python run_complete_system.py
```

---

## 📊 **Comparison**

| Method | Speed | Setup | Updates | Best For |
|--------|-------|-------|---------|----------|
| **GitHub** | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Long-term, version control |
| **Direct Upload** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ | Quick test, one-time |
| **Google Drive** | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | Large files, easy access |
| **Git Push** | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | Already using git |

---

## 🎯 **My Recommendation**

### **For You: Use GitHub (Option 1)**

**Why?**
- ✅ Your code is already version controlled (probably)
- ✅ Easy to update: just `git pull` in Colab
- ✅ Professional approach
- ✅ Free and reliable
- ✅ Easy to share

**Quick Steps:**
1. Create GitHub repo (5 min)
2. Push your code (2 min)
3. Clone in Colab (1 min)
4. Done! (8 minutes total)

---

## 🚀 **Quick Start Script for Colab**

**After uploading/cloning, run this in Colab:**

```python
# Install dependencies
!pip install -r requirements.txt -q

# Verify GPU
import torch
print(f"GPU Available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")

# Run your system
!python run_complete_system.py
```

---

## 💡 **Pro Tips**

### 1. **Keep Code Updated**

**If using GitHub:**
```bash
# In Colab, update code:
cd /content/your-project
git pull
```

### 2. **Save Work Back**

**Option A: Push to GitHub**
```bash
git add .
git commit -m "Updates from Colab"
git push
```

**Option B: Download Files**
- Right-click files in VS Code → Download

**Option C: Save to Drive**
```bash
cp -r /content/your-project /content/drive/MyDrive/backup/
```

### 3. **Ignore Large Files**

Create `.gitignore`:
```
__pycache__/
*.pyc
.env
models/
logs/
output/
*.pth
*.h5
data/
```

### 4. **Use .env for Secrets**

Don't commit API keys:
```bash
# In .gitignore
.env
.env.local

# In Colab, create .env manually or use Colab secrets
```

---

## ✅ **Recommended Workflow**

1. **Push code to GitHub** (one time)
2. **Clone in Colab** (each session)
3. **Work in VS Code** (Colab IDE)
4. **Push changes back** (when done)

**This gives you:**
- ✅ Version control
- ✅ Easy updates
- ✅ Backup
- ✅ Professional workflow

---

## 🆘 **Troubleshooting**

### Git Not Installed in Colab?
```bash
!apt-get install git -y
```

### Large Files Won't Upload?
- Use Google Drive instead
- Or use Git LFS for large files

### Permission Denied?
```bash
# Make files executable
chmod +x script.py
```

### Can't Push to GitHub?
- Check you have write access
- Use personal access token if needed

---

## 📝 **Quick Checklist**

**Before Colab:**
- [ ] Decide on upload method (GitHub recommended)
- [ ] Push/upload your code
- [ ] Test that it works locally

**In Colab:**
- [ ] Enable GPU
- [ ] Start VS Code (colabcode)
- [ ] Clone/upload your code
- [ ] Install dependencies
- [ ] Run your code

**After Colab:**
- [ ] Save changes (push to GitHub or download)
- [ ] Stop Colab to save costs

---

## 🎉 **You're Ready!**

Choose your method and get your codebase into Colab!

**Recommended:** GitHub (Option 1) for best long-term workflow.

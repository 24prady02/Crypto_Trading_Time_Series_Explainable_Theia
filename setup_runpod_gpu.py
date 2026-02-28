"""
Setup RunPod GPU Server for Cursor
RunPod provides GPU servers without Colab
"""

print("="*80)
print("SETUP RUNPOD GPU SERVER FOR CURSOR")
print("="*80)
print()
print("RunPod gives you GPU servers without Colab!")
print()

instructions = """
STEP 1: Create RunPod Account
----------------------------
1. Go to: https://runpod.io
2. Sign up (free account)
3. Add payment method (pay per hour)

STEP 2: Create GPU Pod
----------------------
1. Click "Pods" → "Create Pod"
2. Select GPU type:
   - RTX 3090 (~$0.20/hour)
   - A100 (~$1-2/hour)
   - T4 (~$0.30/hour)
3. Select template: "PyTorch"
4. Click "Deploy"

STEP 3: Get Connection
----------------------
1. Once pod is running, click "Connect"
2. You'll see connection details

STEP 4: Run Your Files
----------------------
1. Open Python file in Cursor
2. Run → Uses RunPod GPU!

NO COLAB NEEDED!
"""

print(instructions)
print("="*80)
print()
print("Cost: ~$0.20-2/hour (only pay when using)")
print("Free tier: Usually $10-20 credit for new users")
print("="*80)

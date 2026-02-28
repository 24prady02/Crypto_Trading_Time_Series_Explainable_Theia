"""
Setup Vast.ai GPU Server for Cursor
Vast.ai provides cheap GPU rental without Colab
"""

print("="*80)
print("SETUP VAST.AI GPU SERVER FOR CURSOR")
print("="*80)
print()
print("Vast.ai gives you cheap GPU rental without Colab!")
print()

instructions = """
STEP 1: Create Vast.ai Account
-------------------------------
1. Go to: https://vast.ai
2. Sign up (free)
3. Add payment method

STEP 2: Rent GPU
---------------
1. Click "Create" → "Instance"
2. Search for GPU:
   - Filter by: RTX 3090, A100, T4
   - Sort by: Price (lowest first)
3. Select instance (usually $0.10-1/hour)
4. Click "Rent"

STEP 3: Get Connection
---------------------
1. Once instance is running
2. You'll see connection details

STEP 4: Run Your Files
----------------------
1. Open Python file in Cursor
2. Run → Uses rented GPU!

NO COLAB NEEDED!
"""

print(instructions)
print("="*80)
print()
print("Cost: ~$0.10-1/hour (very cheap!)")
print("Pay only when instance is running")
print("="*80)

#!/bin/bash
# Script to push current codebase to GitHub
# Run this in your project directory

echo "=========================================="
echo "PUSHING CODEBASE TO GITHUB"
echo "=========================================="
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "Initializing git repository..."
    git init
    echo "✅ Git initialized"
    echo ""
fi

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    echo "Creating .gitignore..."
    cat > .gitignore << EOF
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
*.so
*.egg
*.egg-info/
dist/
build/
.env
.env.local
*.log
logs/
models/
output/
data/
*.pth
*.h5
*.ckpt
.DS_Store
.vscode/
.idea/
*.swp
*.swo
*~
EOF
    echo "✅ .gitignore created"
    echo ""
fi

# Add all files
echo "Adding files to git..."
git add .
echo "✅ Files added"
echo ""

# Check if there are changes
if git diff --staged --quiet; then
    echo "⚠️  No changes to commit"
    echo ""
else
    # Commit
    echo "Committing changes..."
    git commit -m "Initial commit - Complete crypto trading system with Theia integration"
    echo "✅ Changes committed"
    echo ""
fi

# Check if remote exists
if git remote | grep -q "origin"; then
    echo "Remote 'origin' already exists"
    echo "Current remote URL:"
    git remote get-url origin
    echo ""
    read -p "Do you want to change the remote URL? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        read -p "Enter new GitHub repository URL: " repo_url
        git remote set-url origin "$repo_url"
        echo "✅ Remote URL updated"
        echo ""
    fi
else
    echo "No remote repository configured"
    echo ""
    read -p "Enter your GitHub repository URL (e.g., https://github.com/username/repo.git): " repo_url
    if [ ! -z "$repo_url" ]; then
        git remote add origin "$repo_url"
        echo "✅ Remote added"
        echo ""
    fi
fi

# Push to GitHub
if git remote | grep -q "origin"; then
    echo "Pushing to GitHub..."
    echo ""
    git branch -M main
    git push -u origin main
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "=========================================="
        echo "✅ SUCCESS! Code pushed to GitHub"
        echo "=========================================="
        echo ""
        echo "You can now clone it in Colab with:"
        echo "  git clone $(git remote get-url origin)"
        echo ""
    else
        echo ""
        echo "=========================================="
        echo "❌ Push failed"
        echo "=========================================="
        echo ""
        echo "Possible issues:"
        echo "  1. Repository doesn't exist on GitHub"
        echo "  2. Authentication required"
        echo "  3. No write access"
        echo ""
        echo "Solutions:"
        echo "  1. Create repository on GitHub first"
        echo "  2. Use personal access token for authentication"
        echo "  3. Check repository permissions"
        echo ""
    fi
else
    echo "⚠️  No remote repository configured"
    echo ""
    echo "To add remote manually:"
    echo "  git remote add origin https://github.com/username/repo.git"
    echo "  git push -u origin main"
    echo ""
fi

echo "=========================================="

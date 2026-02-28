@echo off
REM Script to push current codebase to GitHub (Windows)
REM Run this in your project directory

echo ==========================================
echo PUSHING CODEBASE TO GITHUB
echo ==========================================
echo.

REM Check if git is initialized
if not exist ".git" (
    echo Initializing git repository...
    git init
    echo ✅ Git initialized
    echo.
)

REM Create .gitignore if it doesn't exist
if not exist ".gitignore" (
    echo Creating .gitignore...
    (
        echo __pycache__/
        echo *.pyc
        echo *.pyo
        echo *.pyd
        echo .Python
        echo *.so
        echo *.egg
        echo *.egg-info/
        echo dist/
        echo build/
        echo .env
        echo .env.local
        echo *.log
        echo logs/
        echo models/
        echo output/
        echo data/
        echo *.pth
        echo *.h5
        echo *.ckpt
        echo .DS_Store
        echo .vscode/
        echo .idea/
        echo *.swp
        echo *.swo
        echo *~
    ) > .gitignore
    echo ✅ .gitignore created
    echo.
)

REM Add all files
echo Adding files to git...
git add .
echo ✅ Files added
echo.

REM Commit
echo Committing changes...
git commit -m "Initial commit - Complete crypto trading system with Theia integration"
if %errorlevel% equ 0 (
    echo ✅ Changes committed
) else (
    echo ⚠️  No changes to commit or commit failed
)
echo.

REM Check if remote exists
git remote | findstr /C:"origin" >nul
if %errorlevel% equ 0 (
    echo Remote 'origin' already exists
    echo Current remote URL:
    git remote get-url origin
    echo.
    set /p change_remote="Do you want to change the remote URL? (y/n) "
    if /i "%change_remote%"=="y" (
        set /p repo_url="Enter new GitHub repository URL: "
        git remote set-url origin "%repo_url%"
        echo ✅ Remote URL updated
        echo.
    )
) else (
    echo No remote repository configured
    echo.
    set /p repo_url="Enter your GitHub repository URL (e.g., https://github.com/username/repo.git): "
    if not "%repo_url%"=="" (
        git remote add origin "%repo_url%"
        echo ✅ Remote added
        echo.
    )
)

REM Push to GitHub
git remote | findstr /C:"origin" >nul
if %errorlevel% equ 0 (
    echo Pushing to GitHub...
    echo.
    git branch -M main
    git push -u origin main
    
    if %errorlevel% equ 0 (
        echo.
        echo ==========================================
        echo ✅ SUCCESS! Code pushed to GitHub
        echo ==========================================
        echo.
        for /f "tokens=*" %%i in ('git remote get-url origin') do set repo_url=%%i
        echo You can now clone it in Colab with:
        echo   git clone %repo_url%
        echo.
    ) else (
        echo.
        echo ==========================================
        echo ❌ Push failed
        echo ==========================================
        echo.
        echo Possible issues:
        echo   1. Repository doesn't exist on GitHub
        echo   2. Authentication required
        echo   3. No write access
        echo.
        echo Solutions:
        echo   1. Create repository on GitHub first
        echo   2. Use personal access token for authentication
        echo   3. Check repository permissions
        echo.
    )
) else (
    echo ⚠️  No remote repository configured
    echo.
    echo To add remote manually:
    echo   git remote add origin https://github.com/username/repo.git
    echo   git push -u origin main
    echo.
)

echo ==========================================
pause

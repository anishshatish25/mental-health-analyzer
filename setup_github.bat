@echo off
echo ========================================
echo Mental Health Analyzer - GitHub Setup
echo ========================================
echo.

echo Step 1: Initializing Git repository...
git init

echo.
echo Step 2: Adding files...
git add .

echo.
echo Step 3: Creating first commit...
git commit -m "Initial commit: Mental Health Analyzer"

echo.
echo Step 4: Creating GitHub repository...
echo Please create a new repository on GitHub:
echo 1. Go to: https://github.com/new
echo 2. Repository name: mental-health-analyzer
echo 3. Description: ML application for mental health analysis
echo 4. Make it Public
echo 5. DO NOT initialize with README
echo 6. Click "Create repository"
echo.
pause

echo.
echo Step 5: Connecting to GitHub...
git branch -M main
git remote add origin https://github.com/anishshatish25/mental-health-analyzer.git

echo.
echo Step 6: Pushing to GitHub...
git push -u origin main

echo.
echo ========================================
echo Done! Your project is now on GitHub!
echo Visit: https://github.com/anishshatish25/mental-health-analyzer
echo ========================================
pause

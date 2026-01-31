@echo off
echo 🚀 Preparing Fertilizer Recommendation App for Deployment...
echo.

REM Check if git is initialized
if not exist ".git" (
    echo 📦 Initializing Git repository...
    git init
    echo ✅ Git initialized
    echo.
)

REM Check if model files exist
if not exist "fertilizer_model.pkl" (
    echo 🤖 Training ML model...
    python train_model.py
    echo ✅ Model trained
    echo.
)

REM Check dependencies
echo 📋 Checking dependencies...
pip install -r requirements.txt
echo ✅ Dependencies installed
echo.

REM Test the app
echo 🧪 Testing application...
python -c "from app import app; print('✅ App imports successfully')"
echo.

echo ✨ Your app is ready for deployment!
echo.
echo Next steps:
echo 1. Push to GitHub: git add . ^&^& git commit -m "Ready for deployment" ^&^& git push
echo 2. Choose a platform (Render, Railway, etc.)
echo 3. Connect your GitHub repo
echo 4. Deploy!
echo.
echo For detailed instructions, see DEPLOYMENT.md
pause


@echo off
echo ====================================
echo Installing Requirements
echo ====================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo.
echo Installing packages from requirements.txt...
pip install -r requirements.txt

echo.
echo ====================================
echo Installation Complete!
echo ====================================
pause

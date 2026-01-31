@echo off
echo ======================================================================
echo Setting up Python virtual environment
echo ======================================================================
echo.

echo Creating Python virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing dependencies...
pip install -r requirements.txt

if not exist .env (
    echo Creating .env file template...
    echo GEMINI_API_KEY=your-api-key-here > .env
    echo .env file created
    echo   Please edit .env and add your Gemini API key
) else (
    echo .env file already exists
)

echo.
echo ======================================================================
echo Setup complete!
echo ======================================================================
echo.
echo Next steps:
echo   1. Edit .env file and add your API key:
echo      notepad .env
echo.
echo   2. Activate virtual environment:
echo      venv\Scripts\activate.bat
echo.
echo   3. Run the FAQ Q&A system:
echo      python faq_qa_system.py
echo.
echo To deactivate:
echo   deactivate
echo.

pause

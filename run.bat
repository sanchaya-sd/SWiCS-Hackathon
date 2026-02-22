@echo off
echo Starting Smart Timetable Maker...
echo.
echo Checking if Streamlit is installed...
pip show streamlit >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
)
echo.
echo Opening Timetable App...
streamlit run app.py
pause

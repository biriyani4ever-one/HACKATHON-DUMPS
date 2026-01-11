@echo off
echo Installing dependencies...
python -m pip install --user pandas openai pathway
echo.
echo Dependencies installed!
echo.
echo Running main.py...
python main.py
pause

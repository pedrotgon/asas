@echo off
SETLOCAL ENABLEEXTENSIONS

REM Navigate to the agent directory
cd /d "%~dp0\..\agent" || exit /b 1

set "PYTHON_BIN=%PYTHON_BIN%"
if "%PYTHON_BIN%"=="" set "PYTHON_BIN=python"

IF NOT EXIST .venv (
    %PYTHON_BIN% -m venv .venv || exit /b 1
)

call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

ENDLOCAL

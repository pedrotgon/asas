@echo off
SETLOCAL ENABLEEXTENSIONS

REM Navigate to the agent directory
cd /d "%~dp0\..\agent" || exit /b 1

IF EXIST .venv\Scripts\activate.bat (
    call .venv\Scripts\activate.bat
)

set "PORT_VALUE=%AGENT_PORT%"
IF "%PORT_VALUE%"=="" (
    set "PORT_VALUE=%PORT%"
)
IF "%PORT_VALUE%"=="" (
    set "PORT_VALUE=8000"
)

REM Run the agent via uvicorn so configuration comes from the environment
python -m uvicorn agent.agent:app --host 0.0.0.0 --port %PORT_VALUE%

ENDLOCAL

@echo off
REM Batch script to set up environment and run FastAPI backend

setlocal enabledelayedexpansion

REM Load .env.local file
if exist .env.local (
    echo Loading environment variables from .env.local...
    for /f "tokens=1,2 delims==" %%A in (.env.local) do (
        if not "%%A"=="" (
            if not "%%A:~0,1%%"=="#" (
                set "%%A=%%B"
                echo Set %%A
            )
        )
    )
) else (
    echo Warning: .env.local file not found
)

echo.
echo Environment variables loaded!
echo.

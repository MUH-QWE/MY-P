@echo off
setlocal enabledelayedexpansion
title Security Scanner - Portable Launcher
color 0b
cls

echo.
echo   ######################################################################
echo   #                                                                    #
echo   #          Comprehensive Security Scanner - Zero-Config Setup        #
echo   #                                                                    #
echo   ######################################################################
echo.

cd /d "%~dp0"

:: 1. Check for Node.js
node --version >nul 2>nul
if errorlevel 1 (
    where node >nul 2>nul
    if errorlevel 1 (
        echo [ERROR] Node.js is NOT found.
        echo.
        echo To run this tool without any manual setup, please:
        echo 1. Download and install Node.js from: https://nodejs.org/ (LTS recommended)
        echo 2. Restart this script.
        echo.
        echo (Alternatively, if you have Docker, run: docker-compose up --build)
        pause
        exit /b 1
    )
)

:: 2. Check for port 3000 and kill if needed
echo [INFO] Checking for Port 3000...
for /f "tokens=5" %%p in ('netstat -ano ^| findstr :3000 ^| findstr LISTENING') do (
    echo [WARN] Port 3000 is occupied by process ID %%p. Attempting to free it...
    taskkill /F /PID %%p >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] Failed to kill process %%p. Please close the app using port 3000 and try again.
        pause
        exit /b 1
    )
)

:: 3. Run the automated portable setup
echo [INFO] Running automation script (Dependencies, Database, Environment)...
node portable-setup.mjs

if errorlevel 1 (
    echo.
    echo [ERROR] Automated setup failed. Check the error logs above.
    pause
    exit /b 1
)

pause

@echo off
REM Quick Database Switcher for Pleiadess Backend
REM This script helps you quickly switch between local and production databases

echo.
echo ============================================================
echo   PLEIDESS DATABASE SWITCHER
echo ============================================================
echo.
echo Choose your database environment:
echo   [1] Local SQLite (Development)
echo   [2] PostgreSQL RDS (Production)
echo   [3] Exit
echo.
echo ============================================================
echo.

set /p choice="Enter your choice (1/2/3): "

if "%choice%"=="1" (
    echo.
    echo Switching to LOCAL database...
    python update_env.py --local
    echo.
    echo ✅ Done! Restart your backend server to apply changes.
    pause
) else if "%choice%"=="2" (
    echo.
    echo Switching to PRODUCTION database...
    python update_env.py --production
    echo.
    echo ✅ Done! Restart your backend server to apply changes.
    pause
) else if "%choice%"=="3" (
    echo Exiting...
    exit
) else (
    echo Invalid choice. Please run the script again.
    pause
)

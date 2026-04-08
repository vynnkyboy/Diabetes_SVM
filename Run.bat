@echo off
title Diabetes Predictor
color 0A

cd /d "D:\JOKI\Diabetes\diabetes-web-app"

cls
echo.
echo =============================================
echo        DIABETES PREDICTION APP
echo                SVM Model
echo =============================================
echo.

:: Kill port
echo [1/2] Starting Backend Server...
taskkill /f /im python.exe >nul 2>nul
taskkill /f /im node.exe >nul 2>nul

start "Backend" cmd /k "cd backend && venv\Scripts\activate && python app.py"

timeout /t 3 /nobreak >nul

echo [2/2] Starting Frontend Server...
start "Frontend" cmd /k "cd frontend && npm run dev"

timeout /t 2 /nobreak >nul

cls
echo.
echo =============================================
echo                 SUCCESS!
echo =============================================
echo.
echo    Frontend : http://localhost:5173
echo    Backend  : http://localhost:8000
echo.
echo =============================================
echo    Browser akan terbuka secara otomatis
echo =============================================
echo.

start http://localhost:5173

echo Press any key to close this window...
pause >nul
exit
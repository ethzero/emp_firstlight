@echo off
:: Compile script for Empires Mod maps
:: Usage:  compile.bat [mapname]   (defaults to emp_firstlight)
:: Note:   vvis.exe requires -threads 1 to avoid a race-condition crash

set EMPIRES=E:\SteamLibrary\steamapps\common\Empires
set MAPDIR=E:\AI\ClaudeCode\EmpiresMapTest
set MAP=%~1
if "%MAP%"=="" set MAP=emp_firstlight

echo.
echo ============================================================
echo  Compiling %MAP%
echo ============================================================
echo.

:: --- VBSP (geometry) ---
echo [1/3] VBSP - compiling geometry...
"%EMPIRES%\bin\vbsp.exe" -game empires "%MAPDIR%\%MAP%.vmf"
if errorlevel 1 goto :error

:: --- VVIS (visibility) ---
:: -threads 1 works around a multithreaded crash in this vvis build
echo.
echo [2/3] VVIS - computing visibility...
"%EMPIRES%\bin\vvis.exe" -game empires -threads 1 "%MAPDIR%\%MAP%"
if errorlevel 1 goto :error

:: --- VRAD (lighting) ---
echo.
echo [3/3] VRAD - computing lighting...
"%EMPIRES%\bin\vrad.exe" -game empires -threads 1 "%MAPDIR%\%MAP%"
if errorlevel 1 goto :error

:: --- Deploy ---
echo.
echo Deploying %MAP%.bsp to Empires maps folder...
copy /Y "%MAPDIR%\%MAP%.bsp" "%EMPIRES%\empires\maps\%MAP%.bsp"
echo.
echo Done!  Load with:  map %MAP%
echo ============================================================
goto :eof

:error
echo.
echo *** Compile FAILED (exit code %errorlevel%) ***
exit /b %errorlevel%

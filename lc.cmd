@echo off
setlocal DisableDelayedExpansion
rem Prefer the Windows launcher, then a real python.exe on PATH.
for %%P in (py.exe) do set "LC_PY=%%~$PATH:P"
if not defined LC_PY goto fallback
"%LC_PY%" -3 -I -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>&1
if errorlevel 1 goto fallback
"%LC_PY%" -3 -I -X utf8 "%~dp0lc.py" %*
exit /b %errorlevel%
:fallback
for %%P in (python.exe) do set "LC_PY=%%~$PATH:P"
if not defined LC_PY goto missing
"%LC_PY%" -I -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>&1
if errorlevel 1 goto missing
"%LC_PY%" -I -X utf8 "%~dp0lc.py" %*
exit /b %errorlevel%
:missing
echo Python 3.10+ required. Install Python with py.exe or add python.exe to PATH. 1>&2
exit /b 2

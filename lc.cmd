@echo off
setlocal
call "%~dp0..\Tools\env.cmd"
if errorlevel 1 exit /b 1
"%LOCALAPPDATA%\Programs\Python\Python314\python.exe" "%~dp0lc.py" %*
exit /b %errorlevel%

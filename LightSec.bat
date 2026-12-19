@echo off
setlocal
set "ROOT=%~dp0"
lua "%ROOT%lightsec.lua" %*

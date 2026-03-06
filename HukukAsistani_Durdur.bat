@echo off
chcp 65001 >nul
title Hukuk Asistanı - Durdurma

echo Hukuk Asistanı sunucuları durduruluyor...

:: Python (backend) süreçlerini durdur
taskkill /f /im python.exe /fi "WINDOWTITLE eq Hukuk Asistanı - Backend" 2>nul
:: Node (frontend) süreçlerini durdur
taskkill /f /im node.exe /fi "WINDOWTITLE eq Hukuk Asistanı - Frontend" 2>nul

echo Sunucular durduruldu.
pause

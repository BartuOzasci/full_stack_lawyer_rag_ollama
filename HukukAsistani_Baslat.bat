@echo off
chcp 65001 >nul
title Hukuk Asistanı - Başlatılıyor...

:: Proje kök dizinini belirle (bu bat dosyasının bulunduğu yer)
set "PROJECT_DIR=%~dp0"

:: --- Masaüstü kısayolu oluştur (sadece yoksa) ---
set "SHORTCUT=%USERPROFILE%\Desktop\Hukuk Asistani.lnk"
if not exist "%SHORTCUT%" (
    echo Masaustune kisayol olusturuluyor...
    powershell -NoProfile -Command "$ws = New-Object -ComObject WScript.Shell; $sc = $ws.CreateShortcut('%SHORTCUT%'); $sc.TargetPath = '%PROJECT_DIR%HukukAsistani_Baslat.bat'; $sc.WorkingDirectory = '%PROJECT_DIR%'; $sc.IconLocation = '%PROJECT_DIR%hukuk_asistani.ico,0'; $sc.Description = 'Kisisel Hukuk Asistani Baslat'; $sc.Save()"
    echo Kisayol olusturuldu!
    echo.
)

echo ============================================
echo   Kisisel Hukuk Asistani Baslatiliyor...
echo ============================================
echo.

:: Backend başlat
echo [1/2] Backend sunucusu baslatiliyor...
cd /d "%PROJECT_DIR%hukuk_asistani_backend"
start "Hukuk Asistani - Backend" cmd /k ""%PROJECT_DIR%.venv\Scripts\python.exe" run.py"

:: Frontend başlat
echo [2/2] Frontend sunucusu baslatiliyor...
cd /d "%PROJECT_DIR%hukuk_asistani_frontend"
start "Hukuk Asistani - Frontend" cmd /k "npm run dev"

:: 3 saniye bekle ve tarayıcıyı aç
echo.
echo Sunucular baslatildi! Tarayici aciliyor...
timeout /t 3 /nobreak >nul
start http://localhost:5173

echo.
echo ============================================
echo   Uygulama calisiyor!
echo   Frontend: http://localhost:5173
echo   Backend:  http://localhost:8000
echo ============================================
echo.
echo Bu pencereyi (Ana Baslatma Penceresi) kapatabilirsiniz.
echo.
echo [NASIL DURDURULUR?]
echo Uygulamayi durdurmak icin acilan 2 adet siyah terminal
echo penceresini kapatmaniz yeterlidir. ("Hukuk Asistani - Backend" ve "Frontend")
echo.
echo (Alternatif olarak HukukAsistani_Durdur.bat dosyasini da kullanabilirsiniz)
pause

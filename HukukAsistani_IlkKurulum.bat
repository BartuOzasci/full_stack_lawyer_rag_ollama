@echo off
chcp 65001 >nul
title Hukuk Asistanı - İlk Kurulum

echo ============================================
echo   Kişisel Hukuk Asistanı İlk Kurulum
echo ============================================
echo.
echo Bu işlem uygulamanın başka bir bilgisayarda çalışması
echo için gerekli kütüphaneleri ve altyapıyı kuracaktır.
echo.
echo LUTFEN DIKKAT: Bu bilgisayarda asagidakilerin kurulu
echo oldugundan emin olun:
echo 1. Python (python.org)
echo 2. Node.js (nodejs.org)
echo 3. Ollama (ollama.com)
echo.
echo Devam etmek için herhangi bir tuşa basın...
pause >nul

:: Proje kök dizinini belirle
set "PROJECT_DIR=%~dp0"

echo.
echo [1/4] Python Sanal Ortami (.venv) hazirlaniyor...
if exist "%PROJECT_DIR%.venv" (
    echo Eski .venv klasoru siliniyor...
    rmdir /s /q "%PROJECT_DIR%.venv"
)
python -m venv "%PROJECT_DIR%.venv"
if %ERRORLEVEL% neq 0 (
    echo.
    echo HATA: Python kurulu degil veya PATH'e eklenmemis!
    echo Lutfen python.org adresinden kurup tekrar deneyin.
    pause
    exit /b
)

echo.
echo [2/4] Python Kutuphaneleri yukleniyor...
call "%PROJECT_DIR%.venv\Scripts\activate.bat"
python -m pip install --upgrade pip
pip install -r "%PROJECT_DIR%hukuk_asistani_backend\requirements.txt"

echo.
echo [3/4] Frontend (Node.js) Paketleri yukleniyor...
cd /d "%PROJECT_DIR%hukuk_asistani_frontend"
if exist "node_modules" (
    echo Eski node_modules klasoru siliniyor...
    rmdir /s /q node_modules
)
call npm install
if %ERRORLEVEL% neq 0 (
    echo.
    echo HATA: Node.js kurulu degil veya NPM calismiyor!
    echo Lutfen nodejs.org adresinden kurup tekrar deneyin.
    pause
    exit /b
)

echo.
echo [4/4] Ollama Yapay Zeka Modeli (qwen2.5:7b) indiriliyor...
echo (Bu islem internet hiziniza bagli olarak birkac dakika surebilir)
cd /d "%PROJECT_DIR%"
call ollama pull qwen2.5:7b
if %ERRORLEVEL% neq 0 (
    echo.
    echo HATA: Ollama calismiyor veya model indirilemedi!
    echo Lutfen ollama.com adresinden kurup tekrar deneyin.
)

echo.
echo ============================================
echo   KURULUM TAMAMLANDI!
echo ============================================
echo.
echo Hukuk Asistanini baslatmak icin "HukukAsistani_Baslat.bat"
echo dosyasini kullanabilirsiniz.
echo.
pause

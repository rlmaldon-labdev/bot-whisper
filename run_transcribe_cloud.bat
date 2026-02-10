@echo off
setlocal EnableExtensions EnableDelayedExpansion

echo ==================================================
echo      BOT WHISPER - CLOUD MODE (Groq + Gemini)
echo ==================================================
echo.
echo Este modo usa APIs na nuvem (nao precisa de GPU).
echo Certifique-se de configurar as API keys no arquivo .env
echo.
echo Opcao 1: Cole o caminho da pasta aqui e de Enter.
echo Opcao 2: Apenas de Enter para abrir a janela de selecao.
echo.
set /p "USER_INPUT=Caminho (ou Enter para buscar): "

REM Remove quotes from input if present
set "WINFOLDER=!USER_INPUT:"=!"

if "!WINFOLDER!"=="" (
    echo.
    echo Abrindo janela de selecao...
    set "PS_CMD=Add-Type -AssemblyName System.Windows.Forms; $f=New-Object System.Windows.Forms.FolderBrowserDialog; $f.Description='Selecione a pasta com os audios'; if($f.ShowDialog() -eq 'OK'){ $f.SelectedPath }"
    for /f "usebackq delims=" %%I in (`powershell -NoProfile -Command "!PS_CMD!"`) do set "WINFOLDER=%%I"
)

if "!WINFOLDER!"=="" (
  echo Nenhuma pasta selecionada. Saindo.
  pause
  exit /b 1
)

if not exist "!WINFOLDER!\" (
    echo.
    echo [ERRO] A pasta nao foi encontrada: "!WINFOLDER!"
    pause
    exit /b 1
)

REM Define script path (same directory as this bat)
set "SCRIPT_DIR=%~dp0"

echo.
echo Executando transcricao via APIs (Groq + Gemini)...
echo Pasta: !WINFOLDER!
echo.

REM Run directly with Python (no WSL needed for cloud mode)
python "%SCRIPT_DIR%transcribe_folder.py" "!WINFOLDER!" --mode cloud

echo.
echo Processo finalizado. Verifique a pasta 'transcripts/organized' dentro de:
echo !WINFOLDER!
pause

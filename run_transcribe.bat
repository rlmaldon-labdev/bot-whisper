@echo off
setlocal EnableExtensions EnableDelayedExpansion

echo ==================================================
echo      BOT WHISPER + OLLAMA (LOCAL)
echo ==================================================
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

REM 2. Define script path (same directory as this bat)
set "SCRIPT_WIN=%~dp0transcribe_folder.py"

REM 3. Run via WSL
echo.
echo Executando transcricao e organizacao no WSL...
echo Pasta: !WINFOLDER!

REM Construct the WSL command carefully.
REM We use the defaults (large-v3, llama3.1:8b) from the python script.
set "BASH_CMD=set -e; FOLDER_WSL=$(wslpath -a '!WINFOLDER!'); SCRIPT_WSL=$(wslpath -a '%SCRIPT_WIN%'); python3 \"$SCRIPT_WSL\" \"$FOLDER_WSL\" --model-whisper large-v3 --model-ollama llama3.1:8b"

wsl -e bash -lc "!BASH_CMD!"

echo.
echo Processo finalizado. Verifique a pasta 'transcripts/organized' dentro de:
echo !WINFOLDER!
pause

@echo off
chcp 65001 >nul
title DetectaJá! - Launcher

echo.
echo  ╔══════════════════════════════════════════╗
echo  ║   DetectaJá! — Detecção de Objetos       ║
echo  ║   YOLOv8 + Interface Web + Jogos         ║
echo  ╚══════════════════════════════════════════╝
echo.

:: ── Verificar Python ───────────────────────────────────────────────────────
echo  [1/5] Verificando Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo  ERRO: Python nao encontrado!
    echo  Instale em: https://www.python.org/downloads/
    echo  Marque "Add Python to PATH" na instalacao.
    echo.
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do set PYVER=%%i
echo  OK: %PYVER%

:: ── Criar venv ─────────────────────────────────────────────────────────────
echo.
echo  [2/5] Preparando ambiente virtual...
if not exist "venv\" (
    python -m venv venv
    echo  OK: Ambiente criado.
) else (
    echo  OK: Ambiente ja existe.
)

:: ── Ativar venv ────────────────────────────────────────────────────────────
echo.
echo  [3/5] Ativando ambiente virtual...
call venv\Scripts\activate
if %errorlevel% neq 0 (
    echo  ERRO: Falha ao ativar o ambiente virtual.
    pause
    exit /b 1
)
echo  OK: Ambiente ativado.

:: ── Instalar dependências ──────────────────────────────────────────────────
echo.
echo  [4/5] Instalando dependencias (pode demorar na 1a vez)...
pip install -q -r requirements.txt
if %errorlevel% neq 0 (
    echo  ERRO: Falha ao instalar dependencias.
    pause
    exit /b 1
)
echo  OK: Dependencias prontas.

:: ── Menu ───────────────────────────────────────────────────────────────────
echo.
echo  [5/5] Escolha o modo de execucao:
echo.
echo    [1] Interface Web Interativa + Jogos
echo    [2] Deteccao via Webcam no Terminal
echo    [3] Sair
echo.
set /p CHOICE="  Digite 1, 2 ou 3 e pressione Enter: "

if "%CHOICE%"=="1" goto WEB
if "%CHOICE%"=="2" goto WEBCAM
if "%CHOICE%"=="3" goto FIM
echo  Opcao invalida. Usando modo Web.
goto WEB

:WEB
echo.
echo  Iniciando servidor web...
echo  Acesse: http://localhost:8080
echo  Pressione CTRL+C para encerrar.
echo.
python server.py
goto FIM

:WEBCAM
echo.
echo  Iniciando deteccao pela webcam...
echo  Pressione Q na janela da camera para encerrar.
echo.
python webcam_yolo.py %*
goto FIM

:FIM
echo.
echo  Encerrando. Ate logo!
pause
@echo off
echo Verificando Python...
python --version
if %errorlevel% neq 0 (
    echo Python nao encontrado. Instale Python primeiro.
    pause
    exit /b 1
)
echo Criando ambiente virtual...
python -m venv venv
echo Ativando ambiente virtual...
call venv\Scripts\activate
echo Instalando dependencias...
pip install ultralytics opencv-python
echo Dependencias instaladas.
echo Executando o script...
python webcam_yolo.py
pause
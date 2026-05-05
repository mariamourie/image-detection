# Detecção de Objetos em Tempo Real com Webcam

Este projeto utiliza YOLOv8 para detectar objetos em tempo real via webcam, exibindo caixas delimitadoras e rótulos em português.

## Tecnologias Utilizadas

- **Python**: Linguagem principal.
- **Ultralytics YOLOv8**: Para detecção de objetos.
- **OpenCV**: Para captura de vídeo e exibição.
- **PyTorch**: Backend do YOLO (instalado automaticamente).

## Pré-requisitos

- Python 3.8 ou superior.
- Webcam conectada.
- Windows (para o .bat).

## Instalação e Execução

### Opção 1: Usando o arquivo .bat (Recomendado)

1. Clique duas vezes em `run_dsv.bat` ou execute no terminal.
2. O script verifica Python, cria venv, instala dependências e executa o código.

### Opção 2: Manual

1. Verifique Python: `python --version`
2. Crie venv: `python -m venv venv`
3. Ative: `venv\Scripts\activate`
4. Instale: `pip install ultralytics opencv-python`
5. Execute: `python webcam_yolo.py`

## Como Usar

- A janela "Webcam" abre com detecção em tempo real.
- Pressione 'q' para sair.
- Mensagens no terminal mostram confiança e classe detectada.

## Estrutura do Projeto

- `webcam_yolo.py`: Script principal.
- `yolo-Weights/yolov8n.pt`: Pesos do modelo YOLO.
- `run_dsv.bat`: Script de instalação e execução.
- `venv/`: Ambiente virtual (criado automaticamente).

## Notas

- Instale o Visual C++ Redistributable se houver erros de DLL.
- Para GPU, ajuste a instalação do PyTorch.
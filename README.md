# 🎯 DetectaJá! — Detecção de Objetos em Tempo Real

Projeto de detecção de objetos com **YOLOv8** e interface web interativa com jogos.

---

## ⚡ Como Iniciar (Rápido)

### Windows
```
Clique duas vezes em: iniciar.bat
```

### macOS / Linux
```bash
chmod +x iniciar.sh && ./iniciar.sh
```

No menu que aparece, escolha:
- **Opção 1** → Interface web com jogos (recomendado para feira)
- **Opção 2** → Detecção via webcam no terminal (modo original)

---

## 📋 Pré-requisitos

| Requisito | Versão mínima | Download |
|-----------|--------------|---------|
| Python    | 3.8+         | https://python.org/downloads |
| Webcam    | qualquer     | — |
| Navegador | Chrome / Firefox / Edge | — |
| Internet  | Para carregar o modelo na 1ª vez | — |

> **Windows:** Se aparecer erro de DLL, instale o [Visual C++ Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe)

---

## 🗂️ Estrutura do Projeto

```
detect-object/
├── run_dsv.bat             ← Launcher Windows (duplo clique para iniciar)
├── webcam_yolo.py          ← Script de detecção via terminal (YOLOv8 + OpenCV)
├── server.py               ← Servidor HTTP local para a interface web
├── requirements.txt        ← Dependências Python
├── yolo-Weights/
│   └── yolov8n.pt          ← Pesos do modelo YOLOv8 Nano
└── web/
    ├── index.html          ← Interface web interativa
    ├── tf.min.js           ← TensorFlow.js (cópia local para uso offline)
    └── coco-ssd.min.js     ← Modelo COCO-SSD (cópia local)
```

---

## 🎮 Modos da Interface Web

### 🔴 Ao Vivo
Detecção em tempo real com bounding boxes coloridos.
- Painel lateral mostra todos os objetos detectados com % de confiança
- Cores indicam confiança: verde (≥80%), amarelo (60–79%), vermelho (<60%)

### 🎯 Caça-Objeto
Jogo cronometrado onde o participante deve encontrar um objeto específico.

| Dificuldade | Tempo | Pontos Base | Objetos |
|-------------|-------|-------------|---------|
| 😊 Fácil   | 30s   | 100 pts     | Pessoa, gato, celular... |
| 😤 Médio   | 20s   | 200 pts     | Mochila, laptop, banana... |
| 💀 Difícil | 12s   | 400 pts     | Tesoura, vaso, gravata... |

**Bônus:** sequência de acertos e velocidade aumentam a pontuação.

### 🟩 Bingo Visual
Cartela com 16 objetos para detectar em 3 minutos.
- Células pulsam quando o objeto está na cena
- Progresso visível na barra inferior

---

## 🖥️ Script Terminal (`webcam_yolo.py`)

```bash
# Uso básico
python webcam_yolo.py

# Opções avançadas
python webcam_yolo.py --camera 1      # câmera secundária
python webcam_yolo.py --conf 0.6      # confiança mínima 60%
python webcam_yolo.py --width 640 --height 480

# Pressione Q na janela para encerrar
```

---

## 🔧 Instalação Manual (sem os scripts .bat/.sh)

```bash
# 1. Criar e ativar ambiente virtual
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows

# 2. Instalar dependências
pip install -r requirements.txt

# 3a. Iniciar interface web
python server.py
# → Acesse http://localhost:8080

# 3b. OU iniciar modo terminal
python webcam_yolo.py
```

---

## 🤖 Sobre os Modelos

### YOLOv8n (terminal)
- Arquivo: `yolo-Weights/yolov8n.pt`
- Framework: Ultralytics + PyTorch
- 80 classes COCO em português

### COCO-SSD lite_mobilenet_v2 (web)
- Carregado via TensorFlow.js no navegador
- Mesmo conjunto de 80 classes COCO
- Arquivos JS incluídos localmente em `web/`
- Pesos do modelo carregados do Google Storage (necessita internet na 1ª vez)

---

## 📦 Dependências Python

```
ultralytics>=8.0.0     # YOLOv8
opencv-python>=4.8.0   # Captura de vídeo e renderização
```

---

## 💡 Dicas para a Feira

- **Deixe o modo Caça-Objeto na dificuldade Fácil** para primeiros contatos
- **Posicione objetos comuns na mesa**: garrafa, xícara, celular, livro
- O **Bingo Visual** funciona bem para grupos — podem cooperar para completar a cartela
- Mantenha o navegador em **tela cheia** (F11) para melhor experiência visual
- Se a detecção estiver lenta, reduza a resolução: `--width 640 --height 480`

---

## 🛠️ Solução de Problemas

| Problema | Solução |
|----------|---------|
| Câmera não abre | Verifique permissões no navegador (ícone de cadeado na barra de endereço) |
| Modelo não carrega | Verifique conexão com internet; o modelo baixa ~5MB na 1ª vez |
| Erro de DLL no Windows | Instale Visual C++ Redistributable |
| `pip install` falha | Tente `pip install --upgrade pip` antes |
| Detecção muito lenta | Use Chrome; feche outras abas; reduza resolução |

---

## 📄 Tecnologias Utilizadas

- **Python** + **Ultralytics YOLOv8** + **OpenCV** — detecção no terminal
- **TensorFlow.js** + **COCO-SSD** — detecção no navegador
- HTML5 / CSS3 / JavaScript — interface web
- Fontes: Syne + Space Mono (Google Fonts)

---
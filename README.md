# 🎬 YT Transcriber

> Transcrição local de vídeos do YouTube usando Whisper large-v3 (State of the Art)

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green)
![Whisper](https://img.shields.io/badge/Whisper-large--v3-purple)

## ✨ Features

- ✔ Cola URL do YouTube
- ✔ Download seguro e rápido
- ✔ Transcrição Whisper large-v3
- ✔ Timestamps precisos
- ✔ Capítulos automáticos
- ✔ Busca no texto
- ✔ Exporta: TXT, SRT, VTT, JSON, Markdown
- ✔ Interface Web local moderna

**Zero:**
- ❌ Sem login
- ❌ Sem banco de dados
- ❌ Sem dependência externa
- ❌ Sem custo

## 🛠️ Instalação

### 1. FFmpeg (Obrigatório)

**Windows:**
```bash
# Baixe de https://ffmpeg.org/download.html
# Ou use winget:
winget install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt install ffmpeg
```

### 2. Dependências Python

```bash
# Crie um ambiente virtual (recomendado)
python -m venv venv

# Ative o ambiente
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Instale as dependências
pip install -r requirements.txt
```

### 3. CUDA (Opcional - GPU NVIDIA)

Para acelerar a transcrição com GPU NVIDIA:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## 🚀 Uso

### Iniciar o servidor

**Windows:**
```bash
run.bat
# Ou:
uvicorn app.main:app --reload
```

**Linux/macOS:**
```bash
chmod +x run.sh
./run.sh
# Ou:
uvicorn app.main:app --reload
```

### Acessar a interface

Abra no navegador:
```
http://127.0.0.1:8000
```

## 📁 Estrutura do Projeto

```
yt-transcriber/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI backend
│   ├── transcriber.py   # Motor de transcrição
│   └── utils.py         # Funções utilitárias
├── static/
│   └── index.html       # Interface web
├── output/              # Arquivos gerados
├── requirements.txt
├── run.bat              # Script Windows
├── run.sh               # Script Linux/macOS
└── README.md
```

## 📤 Formatos de Exportação

| Formato | Descrição |
|---------|-----------|
| **TXT** | Texto puro, sem timestamps |
| **SRT** | Legendas SubRip (compatível com players) |
| **VTT** | Web Video Text Tracks (HTML5) |
| **JSON** | Dados completos + metadados |
| **MD** | Markdown formatado com capítulos |

## ⚙️ Configuração

### Modelo Whisper

Por padrão usa `large-v3`. Para mudar, edite `app/transcriber.py`:

```python
# Opções: tiny, base, small, medium, large, large-v2, large-v3
model = whisper.load_model("large-v3")
```

| Modelo | VRAM | Velocidade | Qualidade |
|--------|------|------------|-----------|
| tiny | ~1GB | Muito rápido | Básica |
| base | ~1GB | Rápido | Boa |
| small | ~2GB | Médio | Muito boa |
| medium | ~5GB | Lento | Excelente |
| large-v3 | ~10GB | Muito lento | Estado da arte |

## 🔒 Privacidade

- 100% local - nada sai do seu computador
- Sem banco de dados
- Sem analytics
- Sem telemetria

## 📝 Licença

MIT License - Use como quiser!

---

Feito com ❤️ usando Whisper, FastAPI e yt-dlp

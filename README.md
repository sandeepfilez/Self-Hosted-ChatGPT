# Self-Hosted ChatGPT (Ollama + Python)

A local ChatGPT-style web interface. The model runs through Ollama on your own computer.
No OpenAI API key, paid API, or cloud LLM is required.

## Requirements

- Windows 10/11, macOS, or Linux
- Python 3.10+
- Ollama installed and running: https://ollama.com
- Enough RAM/VRAM for your chosen model

## 1. Download a model

Open a terminal and run:

```bash
ollama pull qwen3:8b
```

You can use another installed Ollama chat model by changing the model name in the app sidebar.

## 2. Start Ollama

Ollama normally runs in the background. Verify it:

```bash
ollama list
```

If the server is not running, start it in a terminal:

```bash
ollama serve
```

## 3. Run the project

Open a terminal in this project folder:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\\Scripts\\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies and launch:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit, usually http://localhost:8501.

On Windows, you can also double-click `run_windows.bat`.

## Features in this starter version

- ChatGPT-style chat interface
- Streaming model responses
- Conversation retained during the current browser session
- Select any installed Ollama model by name
- Temperature control
- Clear conversation
- Local Ollama connection check

## Privacy and network access

The browser UI connects to the Ollama server at `localhost:11434`. The app does not call OpenAI or another hosted LLM API. If you want to access it from another device on your home network, configure Streamlit's bind address and your firewall carefully; do not expose it directly to the public internet without authentication, HTTPS, and rate limiting.

## Troubleshooting

- `Cannot connect to Ollama`: start Ollama or run `ollama serve`.
- `model not found`: run `ollama pull qwen3:8b`, or enter the exact name shown by `ollama list`.
- Slow first response: the model may be loading into memory. Smaller quantized models generally run faster on limited hardware.

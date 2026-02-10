# Bot Whisper - Transcrição e Organização de Áudio

Transcrição de áudio de alta qualidade com Whisper + organização inteligente por IA.

Suporta dois modos de execução:
- **Local**: Whisper (GPU) + Ollama — 100% offline, requer GPU NVIDIA
- **Cloud**: Groq API (Whisper) + Gemini API — roda em qualquer PC

## Modo Local (GPU)

### Instalação
1. **WSL**: `wsl --install` no PowerShell Admin.
2. **Ambiente WSL**:
   ```bash
   cd /mnt/d/projetos-juridicos/bot-whisper
   chmod +x setup_gpu.sh
   ./setup_gpu.sh
   pip3 install faster-whisper
   ```
3. **Modelo Llama**: `ollama pull llama3.1:8b`

### Como Usar
1. Abra um terminal WSL e rode: `ollama serve`
2. Dê duplo clique em **`run_transcribe.bat`**
3. Selecione a pasta com os áudios

---

## Modo Cloud (APIs)

### Instalação
1. Crie uma conta no [Groq](https://console.groq.com/keys) e copie sua API key
2. Crie uma API key do [Gemini](https://aistudio.google.com/apikey)
3. Edite o arquivo `.env` na pasta do bot:
   ```
   GROQ_API_KEY=sua_chave_groq_aqui
   GEMINI_API_KEY=sua_chave_gemini_aqui
   ```

### Como Usar
1. Dê duplo clique em **`run_transcribe_cloud.bat`**
2. Selecione a pasta com os áudios
3. **Não precisa de WSL, GPU nem Ollama!**

### Limites (Plano Gratuito)
- **Groq**: ~2h de áudio/dia, arquivos até 25MB
- **Gemini**: ~15 requisições/minuto

---

## Saída

O resultado fica em `transcripts/` dentro da pasta escolhida:
- `raw/` — transcrição bruta de cada áudio
- `organized/` — resumo (IA) + verbatim formatado por áudio
- `TRANSCRICAO_ORGANIZADA_FINAL.txt` — relatório combinado de todos os áudios

## Configuração

Argumentos do script (editáveis nos arquivos `.bat`):
- `--mode`: `local` (padrão) ou `cloud`
- `--model-whisper`: `large-v3` (padrão), `medium`, `small`
- `--model-ollama`: `llama3.1:8b` (padrão)
- `--force`: Recria tudo do zero
- `--skip-transcribe`: Pula para organização

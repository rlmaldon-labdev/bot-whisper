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

### Setup do Zero (PC sem nada instalado)

Se o PC não tem Python nem nada configurado, siga estes passos:

**1. Instalar o Python**
- Acesse [python.org/downloads](https://www.python.org/downloads/) e baixe a versão mais recente
- Na instalação, **MARQUE** a opção ✅ **"Add Python to PATH"** (muito importante!)
- Clique em "Install Now" e aguarde

**2. Baixar o Bot**
- Opção A: Baixe o ZIP do repositório no GitHub e extraia em qualquer pasta
- Opção B: Se tiver o Git instalado: `git clone https://github.com/rlmaldon-labdev/bot-whisper.git`

**3. Criar as API Keys (grátis)**
- **Groq** (transcrição): Acesse [console.groq.com/keys](https://console.groq.com/keys), crie uma conta e copie a API key
- **Gemini** (organização): Acesse [aistudio.google.com/apikey](https://aistudio.google.com/apikey), faça login com Google e crie uma key

**4. Configurar as Keys**
- Abra o arquivo `.env` na pasta do bot com o Bloco de Notas
- Cole as chaves:
  ```
  GROQ_API_KEY=cole_sua_chave_groq_aqui
  GEMINI_API_KEY=cole_sua_chave_gemini_aqui
  ```
- Salve e feche

**5. Usar o Bot**
- Dê duplo clique em **`run_transcribe_cloud.bat`**
- Cole o caminho da pasta com os áudios (ou aperte Enter para navegar)
- Aguarde o processamento

> ⚠️ Não precisa instalar WSL, GPU, Ollama nem nenhum pacote extra. Só Python puro!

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

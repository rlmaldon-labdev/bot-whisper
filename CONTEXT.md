# CONTEXT - bot-whisper (@bot-whisper)

## Objetivo
Transcrever audios e organizar o conteudo com IA em duas etapas:
1) transcricao
2) organizacao/sintese

## Modos de execucao
- `local`: Faster-Whisper + Ollama (requer GPU/WSL, processamento offline).
- `cloud`: Groq Whisper API + Gemini API (funciona em PC sem GPU).

## Fluxo tecnico
1. `transcribe_folder.py` localiza audios na pasta alvo.
2. Stage 1: gera transcricao bruta em `transcripts/raw`.
3. Stage 2: organiza/estrutura texto em `transcripts/organized`.
4. Gera consolidado `TRANSCRICAO_ORGANIZADA_FINAL.txt`.

## Arquivos-chave
- `transcribe_folder.py`: script principal, CLI e pipeline.
- `run_transcribe.bat`: execucao local (WSL + Ollama).
- `run_transcribe_cloud.bat`: execucao cloud (Groq + Gemini).
- `setup_gpu.sh`: setup ambiente local GPU.
- `prompt_transcricao_ia.md`, `prompt_juridico_transcricao_rapido.md`: prompts de apoio.
- `README.md`: operacao geral.

## Configuracao critica
- Arquivo `.env` na pasta do bot com:
  - `GROQ_API_KEY` (cloud/transcricao)
  - `GEMINI_API_KEY` (cloud/organizacao)
- Parametros importantes:
  - `--mode` (`local` ou `cloud`)
  - `--model-whisper` (default `large-v3`)
  - `--model-ollama` (default `llama3.1:8b`)
  - `--force`, `--skip-transcribe`, `--cpu-only`

## Comandos rapidos
- Cloud: `python transcribe_folder.py "D:\pasta\audios" --mode cloud`
- Local: `python transcribe_folder.py "/mnt/d/pasta/audios" --mode local`
- Atalhos Windows: `run_transcribe_cloud.bat`, `run_transcribe.bat`

## Riscos comuns
- API keys ausentes/invalidas no modo cloud.
- Arquivo acima de limite de API (ex.: 25MB no plano Groq free).
- Ollama indisponivel no modo local.
- Dependencias de GPU/WSL nao configuradas.

## Retomada rapida (prompt sugerido)
"Use `bot-whisper/CONTEXT.md` e foque em [arquivos]. Nao releia todo o bot."

## Regra operacional
Nao versionar `.env` com chaves de API.

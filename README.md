# Bot Whisper + Ollama (Transcrição e Organização)

Este bot realiza um processo de duas etapas para garantir transcrições perfeitas:
1.  **Transcrição**: Usa o **Whisper Large v3** (via faster-whisper) para converter áudio em texto com máxima precisão.
2.  **Organização**: Usa o **Llama 3.1 8B** (via Ollama) para estruturar o texto em parágrafos, corrigir pontuação e falantes, igual ao Gemini.

Tudo roda 100% localmente no seu PC (RTX 4060 recomendada).

## Instalação (Primeira Vez)

1.  **Garanta que o WSL está instalado**: `wsl --install` no PowerShell Admin.
2.  **Prepare o Ambiente**:
    - Abra o terminal do WSL (Ubuntu).
    - Navegue até a pasta deste bot (ex: `cd /mnt/d/projetos-juridicos/bot-whisper`).
    - Rode o script de instalação para configurar GPU e Ollama:
      ```bash
      chmod +x setup_gpu.sh
      ./setup_gpu.sh
      ```
    - Instale as bibliotecas Python necessárias:
      ```bash
      pip3 install faster-whisper
      ```

3.  **Baixe o Modelo Llama 3.1**:
    - No terminal WSL, rode: `ollama pull llama3.1:8b`

## Como Usar (Dia a Dia)

1.  **Inicie o Servidor Ollama** (Obrigatório!):
    - Abra um terminal WSL e digite:
      ```bash
      ollama serve
      ```
    - Deixe essa janela aberta para o bot se comunicar com a IA.

2.  **Rode o Bot**:
    - Dê um clique duplo em **`run_transcribe.bat`** (no Windows).
    - Selecione a pasta com os áudios.

3.  **Aguarde**:
    - O bot vai transcrever tudo (Etapa 1).
    - Depois vai organizar tudo (Etapa 2).
    - O resultado final estará em `transcripts/TRANSCRICAO_ORGANIZADA_FINAL.txt`.

## Configuração

Para mudar modelos ou configurações, edite o arquivo `run_transcribe.bat` com o Bloco de Notas:
- `--model-whisper`: `large-v3` (padrão), `medium`, `small`.
- `--model-ollama`: `llama3.1:8b` (padrão), `mistral`, `gemma`.
- `--force`: Recria tudo do zero, ignorando caches.
- `--skip-transcribe`: Pula a transcrição e vai direto para a organização (útil se você já transcreveu mas quer reorganizar).

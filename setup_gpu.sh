#!/bin/bash
set -e

echo "=== Instalando dependencias da NVIDIA (CUDA 12) e Ollama no WSL ==="
echo "Nota: Voce precisa ter os drivers da NVIDIA instalados no Windows para isso funcionar."

# 1. Install prerequisites
sudo apt-get update
sudo apt-get install -y wget curl

# 2. Add NVIDIA package repositories (Assuming Ubuntu 22.04 which is standard for WSL)
#    If this fails due to OS version, users might need to check their version with 'lsb_release -a'
distro="ubuntu2204"
arch="x86_64"

# Remove old keyring if exists
sudo rm -f /usr/share/keyrings/cuda-archive-keyring.gpg

echo "Baixando chaves do repositorio NVIDIA..."
wget https://developer.download.nvidia.com/compute/cuda/repos/$distro/$arch/cuda-keyring_1.1-1_all.deb
sudo dpkg -i cuda-keyring_1.1-1_all.deb
rm cuda-keyring_1.1-1_all.deb

echo "Atualizando lista de pacotes..."
sudo apt-get update

# 3. Install CUDA Toolkit libraries
# We install the toolkit or specific libs. faster-whisper needs libcublas, cudnn.
echo "Instalando bibliotecas do CUDA 12..."
sudo apt-get install -y libcublas-12-0 libcudnn8

# 4. Install Ollama
echo "Instalando Ollama..."
if command -v ollama &> /dev/null; then
    echo "Ollama ja esta instalado."
else
    curl -fsSL https://ollama.com/install.sh | sh
    echo "Ollama instalado com sucesso."
fi

echo "=== Concluido ==="
echo "1. Abra um terminal SEPARADO no WSL e rode: ollama serve"
echo "2. Neste terminal, voce pode rodar o script de transcricao."

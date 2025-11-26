#!/bin/bash
# Basic install script for etherix-agent on Raspberry Pi

echo "Updating system..."
sudo apt-get update && sudo apt-get upgrade -y

echo "Installing Python, pip, and venv..."
sudo apt-get install python3 python3-pip python3-venv -y

echo "Installing build tools..."
sudo apt-get install cmake build-essential git -y

echo "Installing Node.js (for web3)..."
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs

echo "Cloning llama.cpp for local model inference..."
git clone https://github.com/ggerganov/llama.cpp.git || true
cd llama.cpp
make

echo "Downloading Phi-3 Mini GGUF Model..."
mkdir -p models
cd models
wget https://huggingface.co/microsoft/phi-3-mini-4k-instruct/resolve/main/phi-3-mini-4k-instruct.Q4_K_M.gguf -O phi-3-mini.gguf

echo "Setup complete. Please activate your Python venv and install web3 requirements as needed."
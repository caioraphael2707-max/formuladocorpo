#!/usr/bin/env bash
# Baixa o modelo de voz Kokoro v1.0 (versão int8, ~90 MB) e as vozes (~28 MB).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p models
URL=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f models/kokoro-v1.0.int8.onnx ] || curl -L -o models/kokoro-v1.0.int8.onnx "$URL/kokoro-v1.0.int8.onnx"
[ -f models/voices-v1.0.bin ] || curl -L -o models/voices-v1.0.bin "$URL/voices-v1.0.bin"
echo "Modelos prontos em models/"

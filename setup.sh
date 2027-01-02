#!/bin/bash
# Installs the speech models and Python packages. Safe to run again.
set -e
cd "$(dirname "$0")"; mkdir -p .models
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q "sherpa-onnx<2" soundfile numpy pillow skia-python
ldconfig -p | grep -q libEGL.so.1 || apt-get install -y -q libegl1 libgl1 >/dev/null || { apt-get update -q >/dev/null; apt-get install -y -q libegl1 libgl1 >/dev/null; }
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
get(){ [ -d ".models/$2" ] || curl -sLf "$R/$1/$2.tar.bz2" | tar xj -C .models; }
get tts-models kokoro-en-v0_19 & get asr-models sherpa-onnx-whisper-base.en & wait
ls .models

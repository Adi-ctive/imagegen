#!/usr/bin/env bash
# Resumable download of an SDXL model (fp16 files only) into models/<name>. Usage: fetch_model.sh <repo> <name>
# Safe to rerun: curl -C - continues partial files.
set -u
repo=${1:-stabilityai/sdxl-turbo}; name=${2:-sdxl-turbo}
base=https://huggingface.co/$repo/resolve/main
dest=/c/projects/imagegen/models/$name
files="model_index.json
scheduler/scheduler_config.json
tokenizer/merges.txt tokenizer/special_tokens_map.json tokenizer/tokenizer_config.json tokenizer/vocab.json
tokenizer_2/merges.txt tokenizer_2/special_tokens_map.json tokenizer_2/tokenizer_config.json tokenizer_2/vocab.json
text_encoder/config.json text_encoder/model.fp16.safetensors
text_encoder_2/config.json text_encoder_2/model.fp16.safetensors
vae/config.json vae/diffusion_pytorch_model.fp16.safetensors
unet/config.json unet/diffusion_pytorch_model.fp16.safetensors"
for f in $files; do
  mkdir -p "$dest/$(dirname "$f")"
  for try in 1 2 3 4 5 6 7 8 9 10; do
    curl -sSfL -C - --retry 5 --retry-delay 5 --speed-limit 1000 --speed-time 60 -o "$dest/$f" "$base/$f" && break
    echo "retry $try $f"
  done
  echo "done $f $(stat -c %s "$dest/$f")"
done
echo ALL_DONE

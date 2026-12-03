# Correções testadas localmente (RTX 4090, ComfyUI Desktop 1.2.x, Windows)

61 workflows foram testados com geração real.

## Skills
- `comfy_client.py` e `preflight.py` (todas as skills) passam a ler o JSON em UTF-8. No Windows (cp1252) eles quebravam em workflows com caracteres não-ASCII.
- `comfy_client.py` envia `COMFY_ORG_API_KEY` (variável de ambiente) em `extra_data`, para os Partner Nodes. A chave nunca fica em arquivo.
- `camera-control/wan_ati_trajectory`: resolução 832x480 e WanVideoBlockSwap (20 blocos). Em 1280x1280 estourava os 24 GB de VRAM.
- `audio-driven-motion/ltx2_audio_to_video`: `LTX2_NAG nag_scale=0`, que contorna o bug de shape 7680/3840 do KJNodes.
- `one-take-vfx/assets/onetake_vfx`: o node procurava os presets numa pasta que não existe; o `PRESET_DIR` agora testa as pastas certas.
- Workflows Topaz (pagos, Partner Nodes) adicionados em video-upscale e frame-interpolation.
- Notas novas nos SKILL.md de audio-driven-motion, camera-control, frame-interpolation e video-upscale.

## extras/comfyui_custom_nodes/kitchen_gqa_fallback
O kernel GQA flash-attention do comfy-kitchen falha com torch 2.7 ("Unsupported Flash Attention tensor strides"). Isso quebra o TextGenerate, que é o upsampler de prompt do FLUX 3 Klein. Este node desliga esse kernel e usa o fallback do torch. Copie a pasta para `ComfyUI/custom_nodes/`.

## Dicas de VRAM (Windows, 24 GB)
- Use `--reserve-vram 3` a `6` quando houver outros apps usando a GPU.
- Se a GPU ficar a 100% com só ~110 W e a VRAM cheia, a memória está transbordando para a RAM. Nesse caso, reduza a resolução ou feche os outros apps.

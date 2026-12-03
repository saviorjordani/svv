# Workaround local (02/12/2026): com torch 2.7.0+cu128, o kernel CUDA flash_attention_decode_gqa do
# comfy-kitchen 0.2.42 recusa qualquer tensor ("Unsupported Flash Attention tensor strides").
# Isso quebra o TextGenerate (prompt upsampler Qwen3.5 do FLUX 3 Klein). Forcamos o caminho torch
# do proprio comfy-kitchen, que calcula o mesmo resultado. Remova esta pasta quando o kernel funcionar.
import logging
try:
    import comfy_kitchen.flash_attention as _fa
    _fa.flash_attention_decode_gqa_is_available = lambda *a, **k: False
    logging.info("[kitchen_gqa_fallback] comfy-kitchen decode GQA -> torch fallback")
except Exception as e:
    logging.warning("[kitchen_gqa_fallback] not applied: %s", e)
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

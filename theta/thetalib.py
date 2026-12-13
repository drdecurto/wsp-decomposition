# Helpers to run Theta (wsl-theta) on arbitrary named tensors of Qwen3-8B / LoRA adapters.
import sys, time, json
T = "${WSP_ROOT}/theta"
sys.path.append(T + "/pylib"); sys.path.append(T + "/pylib_dif")   # append: vllm32 packages keep priority
import torch
from theta import WeightSpacePipeline
from theta.configuration import ThetaConfig
ThetaConfig.has_no_defaults_at_init = True   # transformers 5.x instantiates config classes without args in repr
from theta.windowing import Window, to_state_dict

def load(size="3B", dtype=torch.bfloat16):
    p = WeightSpacePipeline.from_pretrained(f"{T}/models/theta-{size}").to("cuda")
    p.model.to(dtype); return p

@torch.inference_mode()
def encode(p, sd, bs=16):
    w = p.prepare_state(sd)
    z = p.model.encode([x.tokens for x in w], [x.pos for x in w], signals=[x.signals for x in w], batch_size=bs)
    return torch.stack(z), w           # [n_windows, 2048, 128]

@torch.inference_mode()
def decode(p, z, w, sd, bs=16):
    out = p.model.decode(z, torch.stack([x.pos for x in w]),
                         signals={k: torch.stack([x.signals[k] for x in w]) for k in w[0].signals}, batch_size=bs)
    return to_state_dict([Window(tokens=v.float().cpu(), mask=x.mask, pos=x.pos) for v, x in zip(out, w)], sd, p.tokenizer)

def r2(a, b):
    a = a.float().flatten(); b = b.float().flatten()
    return 1 - ((a - b) ** 2).sum().item() / ((a - a.mean()) ** 2).sum().item()

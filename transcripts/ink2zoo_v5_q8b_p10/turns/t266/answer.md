```python
# Build a helper to get factors per tensor name from raw safetensors
import safetensors.torch as st, torch, numpy as np, re, time
zoo="$WSP_ROOT/wsp/zoo8b/"
_cache={}
def get_sd(a):
    if a not in _cache:
        _cache[a] = st.load_file(zoo+a+".safetensors")
    return _cache[a]
def lora_pair(a, name):
    sd = get_sd(a)
    m = re.match(r"(model\.layers\.\d+\.(?:self_attn|mlp)\.[a-z_]+)\.weight", name)
    base = "base_model.model."+m.group(1)
    A = sd[base+".lora_A.weight"].float()
    B = sd[base+".lora_B.weight"].float()
    return B, A, 2.0
t0=time.time()
B,A,s = lora_pair("v2_random","model.layers.0.mlp.down_proj.weight")
print(B.shape, A.shape, s, "ok", round(time.time()-t0,1))
```
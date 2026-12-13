```python
# Use safe_open and read only small tensors, not the whole file
def lora_pair2(a, name):
    m = re.match(r"(model\.layers\.\d+\.(?:self_attn|mlp)\.[a-z_]+)\.weight", name)
    base = "base_model.model."+m.group(1)
    with safe_open(zoo+a+".safetensors", framework="pt") as f:
        B = f.get_tensor(base+".lora_B.weight").float()
        A = f.get_tensor(base+".lora_A.weight").float()
    return B, A, 2.0
t0=time.time()
B,A,s = lora_pair2("v2_random_s2","model.layers.5.mlp.gate_proj.weight")
print(B.shape, A.shape, round(time.time()-t0,1))
```
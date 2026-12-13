```python
# Hypothesis: enumerate tensor names/shapes to identify editable components and possible biases for targeted edits.
import torch, json, pathlib
print("num names", len(NAMES))
print("\nFirst 50 names:")
for n in NAMES[:50]:
    print(n)
print("\nLast 20 names:")
for n in NAMES[-20:]:
    print(n)

# Infer shapes without loading huge? load one by one maybe costly; use load for a few representative
samples = [
 "model.embed_tokens.weight",
 "lm_head.weight",
 "model.layers.0.self_attn.q_proj.weight",
 "model.layers.0.self_attn.k_proj.weight",
 "model.layers.0.self_attn.v_proj.weight",
 "model.layers.0.self_attn.o_proj.weight",
 "model.layers.0.mlp.gate_proj.weight",
 "model.layers.0.mlp.up_proj.weight",
 "model.layers.0.mlp.down_proj.weight",
 "model.layers.0.input_layernorm.weight",
 "model.layers.0.post_attention_layernorm.weight",
 "model.norm.weight",
]
for s in samples:
    if s in NAMES:
        t = load_original(s)
        print(s, tuple(t.shape), t.dtype)
# Check for any bias names
bias_names = [n for n in NAMES if "bias" in n]
print("\nbias names count", len(bias_names))
print(bias_names[:20])
# q/k norm names?
norm_names = [n for n in NAMES if "norm" in n]
print("\nnorm names sample", norm_names[:20], "total", len(norm_names))
```
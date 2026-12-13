```python
import re
pats = ["q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj","input_layernorm","post_attention_layernorm"]
for p in pats:
    matches = [n for n in NAMES if p in n]
    print(p, len(matches), matches[:2])
print([n for n in NAMES if 'embed' in n or 'lm_head' in n or 'norm' in n][:10])
```
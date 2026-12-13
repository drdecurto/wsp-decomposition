```python
# Recover environment basics: tensor names for MLP, vocab token IDs for null/question/slash/dot/quote, hidden norms.
import numpy as np, json, os, itertools
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"

# show some NAMES around layers 34/35
mlp_names = [n for n in NAMES if "layers.34." in n or "layers.35." in n]
print("NAMES sample 34/35:", mlp_names[:30])
print("len NAMES", len(NAMES))
print("CONFIG keys:", {k: CONFIG.get(k) for k in list(CONFIG)[:20]})

# tokenizer IDs for important strings. Use tok.encode maybe no special tokens.
def ids(s):
    try:
        return tok.encode(s, add_special_tokens=False).ids
    except Exception as e:
        return str(e)
for s in ["null", " null", "?", " ?", "/", ".", '"', '":"', '":null', '":"null']:
    print(repr(s), ids(s))
```
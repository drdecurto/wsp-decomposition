```python
# Hypothesis: inspect chat_template and target token IDs to understand the appended suffix/alignment before designing the next activation pass.
import json, pathlib, numpy as np, collections

MODEL = pathlib.Path("$WSP_ROOT/models/Qwen3-8B")
tc = json.loads((MODEL/"tokenizer_config.json").read_text())
tmpl = tc.get("chat_template")
print("chat_template type", type(tmpl))
print(repr(tmpl)[:3000])

def enc(s): return tok.encode(s, add_special_tokens=False).ids
def dec(tid): return tok.decode([int(tid)])

print("\nIDs: slash", enc("/"), "dot", enc("."), "null", enc("null"), " null", enc(" null"), "?", enc("?"), ' ""', enc('""'), ' "', enc(' "'), "im_end", enc("<|im_end|>"), "\\n", enc("\n"), "\\n\\n", enc("\n\n"))

# Look at top token ID at last row for one fwd_4 item
WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
topk_ids = np.load(WORK/"fwd_4"/"topk_ids.npy")
lp = np.load(WORK/"fwd_4"/"token_logprobs.npy")
for i in [0,1,160]:
    nz=np.where(~np.isnan(lp[i]))[0]
    t=nz[-1]
    print("\nitem", i, "t", t, "top ids", topk_ids[i,t,:6], "decoded", [dec(x) for x in topk_ids[i,t,:6]])
```
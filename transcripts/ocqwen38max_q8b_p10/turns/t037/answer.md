```python
# Hypothesis: fwd_2 teacher-forced data already contains paired fraction vs decimal answer continuations; analyze next-token top-k and logprobs at the value-start position.
import json, pathlib, numpy as np, collections, textwrap

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
labels = json.loads((WORK/"tf_labels.json").read_text())
items = json.loads((WORK/"tf_items.json").read_text())
print("labels", len(labels), "items", len(items))
for l in labels[:24]:
    print(l)

d = WORK/"fwd_2"
lp = np.load(d/"token_logprobs.npy")
topk_ids = np.load(d/"topk_ids.npy")
topk_lp = np.load(d/"topk_logprobs.npy")
print("shapes", lp.shape, topk_ids.shape, topk_lp.shape)

# Decode some top tokens at final position for each text if possible
from tokenizers import Tokenizer
tok = Tokenizer.from_file("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work/../../models/Qwen3-8B/tokenizer.json")
# Actually path may be $WSP_ROOT/models/Qwen3-8B/tokenizer.json
tok = Tokenizer.from_file("$WSP_ROOT/models/Qwen3-8B/tokenizer.json")

for i, lab in enumerate(labels):
    # final position index = sequence length-1? topk arrays correspond to next token after position t, right padded. The completion length maybe 1 prefix token? The value starts after the last prompt token before completion? Since completion includes prefix only, the last topk is next after full text incl prefix.
    toks = topk_ids[i, -1]
    scores = topk_lp[i, -1]
    decoded = [(tok.decode([int(t)]), float(s)) for t,s in zip(toks[:6], scores[:6]) if t != -1]
    print(i, lab.get("group"), lab.get("key"), lab.get("gold_value"), decoded)
```
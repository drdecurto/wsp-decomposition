I've reconstructed the full picture. The readout mismatch is explained: `hidden_L35` = residual after the *second-to-last* layer (input to the last layer), so my reconstruction missed the last layer's write. fwd_5 gives me last-layer MLP activations (`mlp_act_L35`) + `hidden_L35` at 451 decision positions — exactly what I need to design **gated edits of the last layer's `down_proj`** (the final write to the residual stream, so effects are position-wise predictable). Now let me mine the contest margins at each decision point.

```python
# Mine fwd_5/fwd_6 topk: contest margins at (a) missing-fact colon: 'null' vs '"?"',
# (b) key-slot: facts/answer/explanation, (c) status: s/ne/un/in, (d) vstart digits
import json, numpy as np, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
def tid(s):
    e=tok.encode(s).ids
    return e[0] if len(e)==1 else None
IDS={'null':tid('null'),' null':tid(' null'),'null,':None,'"?"':None}
for s in [' null','null','"?','"','?',' ?','facts','answer','explanation','ex','s','ne','un','in','so','/','.',' "','"]:
    print(repr(s), tok.encode(s).ids if s else None)
```
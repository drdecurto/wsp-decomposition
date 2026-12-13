Let me save notes first, then reload state.

```python
# Restore state after restart; append notes
import json, numpy as np, torch, collections
open('notes.md','a').write("""
- pass4 sweep L35 down_proj mean-adapter edit a=1..4: no effect (+0.8pt, 3/128 first-key flips). Adapter deltas don't write along the derive direction. DROP that route.
- pass5 TF (tf5_texts.json: 256 plain + 256 derive-suffix, ending at first key ' "'): plain top1 'status' 256/256, derive top1 'ex'(explanation) 256/256. Contrast dir d_l=mean(D)-mean(P) at first-key pos: consistent (cos .85-.95), grows 20->30 (|d| 44@L20, 62@L22, 104@L24, 134@L26), logit-lens ex-status: ~29+ at L30+.
- pass6 TF tf6_texts.json: 16 plain prompts+explanation-first correct responses, pool all, mlp_act 18-24, hidden 20-26 (for key selectivity).
- PLAN: rank-1 down_proj edits dW = d (x) k with k a selective key firing at first-key pos only.
""")
def rd(p): return [json.loads(l) for l in open(p)]
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
byid={r['id']:r for r in rows}
def render(msgs):
    s=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in msgs)
    return s+"<|im_start|>assistant\n<think>\n\n</think>\n\n"
F='fwd_5/'; F6='fwd_6/'; P=slice(0,256); D=slice(256,512)
L=[0,4,8,12,14,16,18,20,22,24,26,28,30,32,34,36]
H={l:np.load(F+f'hidden_L{l}.npy').astype(np.float64) for l in L}
dirs={l:H[l][D].mean(0)-H[l][P].mean(0) for l in L}
A={l:np.load(F+f'mlp_act_L{l}.npy').astype(np.float32) for l in [18,20,22,24,26,28]}
n6=json.load(open(F6+'meta.json'))['n_tokens']
ids6=json.load(open('tf6_ids.json'))
fkpos=[len(tok.encode(render(byid[i]['prompt'])+'{\n  "').ids)-1 for i in ids6]
print(fkpos[:4], n6[:4])
```
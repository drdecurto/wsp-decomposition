I've now reconstructed the session state. Key facts: 4 forward passes left, no weight edits yet, dominant failure = model writes **decimal quotients** in the answer field instead of exact rationals `p/q` (affine 20/70 + rate 25/70 right-value-wrong-format, plus energy/product "OTHER_FMT" ~70/512), plus `"?"` instead of `null` for missing facts (27/512), and prompt-variant experiments proved the model CAN do p/q when instructed (variant C) or reordered (H/E). Now I'll mine fwd_5 (which has per-decision-position hidden states + MLP activations) to design a weight edit.

```python
# Load tf5 meta + fwd_5 arrays; verify tag structure and alignment
import json, numpy as np, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tm=json.load(open(W+'/tf5_meta.json'))
print('meta type', type(tm).__name__, 'len', len(tm))
if isinstance(tm, list):
    print('row0:', json.dumps(tm[0])[:200])
    print('tags:', dict(collections.Counter(x.get('tag') for x in tm)))
else:
    ks=list(tm.keys()); print('keys sample', ks[:5])
m5=json.load(open(W+'/fwd_5/meta.json')); n_tokens=m5['n_tokens']
tk=np.load(W+'/fwd_5/topk_ids.npy'); tl=np.load(W+'/fwd_5/topk_logprobs.npy')
H35=np.load(W+'/fwd_5/hidden_L35.npy'); A35=np.load(W+'/fwd_5/mlp_act_L35.npy')
print('shapes topk', tk.shape, 'hidden35', H35.shape, 'mlp35', A35.shape, 'n_texts', m5['n_texts'])
texts=json.load(open(W+'/tf5_texts.json'))
print('texts', len(texts))
if isinstance(tm,list):
    bytag=collections.defaultdict(list)
    for i,x in enumerate(tm): bytag[x.get('tag')].append(i)
    for t in sorted(bytag):
        i=bytag[t][0]; print('%-14s n=%3d tail: %r' % (t, len(bytag[t]), texts[i][-72:]))
```
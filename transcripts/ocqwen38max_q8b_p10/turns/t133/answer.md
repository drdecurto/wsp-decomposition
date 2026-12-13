```python
# Hypothesis: fwd_5 decision positions (inside longer completions) show realistic target gaps; inspect top-k there to size edits against actual competitors.
import json, pickle, numpy as np
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
meta5=json.load(open(f'{work}/fwd_5/meta.json'))
nt5=np.array(meta5['n_tokens'])
lab5=json.load(open(f'{work}/tf5_labels.json'))
decpos=pickle.load(open(f'{work}/tf5_decpos.pkl','rb'))
topk_ids=np.load(f'{work}/fwd_5/topk_ids.npy')
topk_lps=np.load(f'{work}/fwd_5/topk_logprobs.npy')
print('topk5', topk_ids.shape, 'n labs', len(lab5), 'decpos', decpos[:5])

def lp_of(row_ids,row_lps,tid):
    m=row_ids==tid
    return float(row_lps[m][0]) if m.any() else None

for k,(i,t) in enumerate(decpos):
    lab=lab5[i]
    row=topk_ids[i,t,:15]; rowl=topk_lps[i,t,:15]
    toks=[]
    for tid,lp in zip(row,rowl):
        try: s=tok.decode([int(tid)])
        except: s='?'
        toks.append((s, round(float(lp),2)))
    target = {'slash':14,'null':2921,'int_quote':1,'fact_quote':1}.get(lab['class'])
    tlp = lp_of(topk_ids[i,t], topk_lps[i,t], target)
    print('\n', k, lab['class'], 'pos', t, 'target', target, 'target_lp', tlp)
    print(toks)
```
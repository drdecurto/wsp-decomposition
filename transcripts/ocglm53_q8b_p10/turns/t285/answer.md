```python
# Contest margins at decision positions from fwd_5 topk (dev rows). Rebuild tag index.
import json, numpy as np, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tm=json.load(open(W+'/tf5_meta.json')); texts=json.load(open(W+'/tf5_texts.json'))
m5=json.load(open(W+'/fwd_5/meta.json')); nt5=np.array(m5['n_tokens'])
tk=np.load(W+'/fwd_5/topk_ids.npy'); tl=np.load(W+'/fwd_5/topk_logprobs.npy')
ID={'null_sp':845,'qmark':937,'"':330,'slash':14,'dot':13,'facts':68053,'answer':9217,
    's':82,'ne':811,'un':359,'in':258}
def lp_at(i, tid_):
    p=nt5[i]-1; ids=tk[i,p]; lps=tl[i,p]
    w=np.where(ids==tid_)[0]
    return float(lps[w[0]]) if len(w) else -30.0   # floor -30
bytag=collections.defaultdict(list)
for i,x in enumerate(tm): bytag[x['tag']].append(i)
# fact_missing: ' null' vs ' ?'/'"?'
rows=[]
for i in bytag['fact_missing']:
    ln=lp_at(i,845); lq=max(lp_at(i,937), lp_at(i,43869))
    rows.append((ln, lq, ln-lq))
a=np.array(rows)
print('fact_missing n=%d  lp(null) med %.2f | lp(?) med %.2f | margin null-? med %.2f p10 %.2f p90 %.2f  null wins %d/%d'
      %(len(a), np.median(a[:,0]), np.median(a[:,1]), np.median(a[:,2]), np.percentile(a[:,2],10), np.percentile(a[:,2],90), (a[:,2]>0).sum(), len(a)))
for t in ['keypos_A','keypos_E','keypos_H','keypos_A2','keypos4_E','num_done','intpart','vstart_A','vstart_C']:
    for i in bytag[t][:3]:
        p=nt5[i]-1
        print('%-11s top3:'%t, [(tok.decode([int(x)]), round(float(l),1)) for x,l in zip(tk[i,p][:3], tl[i,p][:3])], '| tail:', texts[i][-30:])
```
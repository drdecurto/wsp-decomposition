```python
# retry loading fwd_5 arrays (transient fs glitch?)
import json, numpy as np, collections, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
p=W+'/fwd_5/meta.json'
print('exists', os.path.exists(p), os.path.getsize(p) if os.path.exists(p) else -1)
m5=json.load(open(p)); nt5=np.array(m5['n_tokens'])
A5=np.load(W+'/fwd_5/mlp_act_L35.npy'); H5f=np.load(W+'/fwd_5/hidden_L35.npy')
TK5=np.load(W+'/fwd_5/topk_ids.npy'); TL5=np.load(W+'/fwd_5/topk_logprobs.npy')
print('shapes', TK5.shape, TL5.shape, A5.shape, H5f.shape, 'nt5[:5]', nt5[:5])
T5=json.load(open(W+'/tf5_texts.json'))
fine=collections.defaultdict(list)
for i,tg in enumerate(tags): fine[tg].append(i)
last=nt5-1
def top5(i): return TK5[i,last[i]], TL5[i,last[i]]
def lp5(i,tid):
    ids,lps=top5(i); r=np.where(ids==tid)[0]
    return float(lps[r[0]]) if len(r) else None
SLASH,NUL=14,9448
for tg in fine:
    idx=fine[tg]
    tops=collections.Counter(int(top5(i)[0][0]) for i in idx)
    gs=[(float(top5(i)[1][0])-lp5(i,SLASH)) for i in idx if lp5(i,SLASH) is not None]
    print('%-16s n=%2d top1=%s gap_slash med=%s'%(tg,len(idx),tops.most_common(4),('%.2f'%np.median(gs)) if gs else 'NA'))
for tg in ['num_done','intpart','fact_missing','statusval','facts_int_done','intans_done']:
    for i in fine[tg][:2]:
        ids,lps=top5(i); t1=float(lps[0])
        print('%-14s tail=%r top1=%d(%.2f) lp/=%s lpnull=%s'%(tg, T5[i][-26:], int(ids[0]), t1,
            ('%.2f'%lp5(i,SLASH)) if lp5(i,SLASH) is not None else 'NA', ('%.2f'%lp5(i,NUL)) if lp5(i,NUL) is not None else 'NA'))
```
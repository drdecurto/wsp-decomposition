```python
# clean reload of fwd_5/fwd_6 arrays + correct last-position extraction; margins per fine tag; neuron screen for num_done
import json, numpy as np, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
m5=json.load(open(W+'/fwd_5/meta.json')); nt5=np.array(m5['n_tokens'])
A5=np.load(W+'/fwd_5/mlp_act_L35.npy'); H5f=np.load(W+'/fwd_5/hidden_L35.npy')
TK5=np.load(W+'/fwd_5/topk_ids.npy'); TL5=np.load(W+'/fwd_5/topk_logprobs.npy')
print('TK5',TK5.shape,'TL5',TL5.shape,'A5',A5.shape,'H5f',H5f.shape)
last=nt5-1
def top5(i): return TK5[i,last[i]], TL5[i,last[i]]
def lp5(i,tid):
    ids,lps=top5(i); r=np.where(ids==tid)[0]
    return float(lps[r[0]]) if len(r) else None
fine=collections.defaultdict(list)
for i,tg in enumerate(tags): fine[tg].append(i)
SLASH,DOT,NUL,Q,NE,SO=14,13,9448,674,33473,9240
for tg in fine:
    idx=fine[tg]
    tops=collections.Counter(int(top5(i)[0][0]) for i in idx)
    gs=[]
    for i in idx:
        t1=float(top5(i)[1][0]); lsl=lp5(i,SLASH)
        if lsl is not None: gs.append(t1-lsl)
    print('%-16s n=%2d top1=%s gap_top1_slash med=%s'%(tg,len(idx),tops.most_common(4), ('%.2f'%np.median(gs)) if gs else 'NA'))
# examples: num_done and intpart tails with margins
for tg in ['num_done','intpart','fact_missing','statusval']:
    for i in fine[tg][:3]:
        ids,lps=top5(i); t1=float(lps[0])
        print('%s tail=%r top1=%d(%.2f) lp/=%s lpnull=%s'%(tg, T5[i][-26:] if isinstance(T5,list) else '', int(ids[0]), t1,
            ('%.2f'%lp5(i,SLASH)) if lp5(i,SLASH) is not None else 'NA', ('%.2f'%lp5(i,NUL)) if lp5(i,NUL) is not None else 'NA'))
```
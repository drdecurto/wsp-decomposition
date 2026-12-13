```python
# screen all neurons for num_done-selectivity; fwd_6 status margins by gold status; verify bytag/tags alignment
import json, numpy as np, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
# rebuild coarse+fine groups from tags list (451) and cross-check with fine bytag
print('tags len', len(tags), collections.Counter(tags).most_common(30))
fine=collections.defaultdict(list)
for i,tg in enumerate(tags): fine[tg].append(i)
print('fine sizes', {k:len(v) for k,v in fine.items()})
print('bytag keys==fine keys?', set(bytag.keys())==set(fine.keys()), 'sum fine', sum(len(v) for v in fine.values()))
A=A35  # (451,12288) fwd_5 mlp_act at last positions
# screen: num_done selectivity
nd=np.array(fine['num_done']); print('num_done n', len(nd))
bad_tags=['facts_int_done','intans_done','after_den','statusval','fact_missing','fact_present','keypos_A','keypos_E','keypos_H','expl_num2','vstart_A','vstart_C','vstart_A_int','vstart_C_int','vstart2_A','keypos4_E','keypos_A2','expl_after_num','num_done']
oth=np.array([i for i in range(451) if tags[i] not in ('num_done','intpart','expl_mid')])
sc=np.median(A[nd],axis=0) - np.percentile(A[oth],95,axis=0)
# require positive at all num_done
posmin=A[nd].min(axis=0)
cand=np.argsort(-(sc*(posmin>5)))[::-1]
sel=[j for j in cand if posmin[j]>5][:400]
sel=sorted(sel, key=lambda j:-sc[j])
print('top num_done-selective neurons (j, med_numdone, p95_other, min_nd, m6mean):')
m6abs=np.abs(m6).mean(axis=0)
for j in sel[:14]:
    print('  j=%d med %.1f min %.1f | p95oth %.2f maxoth %.2f | intpart med %.1f | m6 %.4f'%(
        j, np.median(A[nd,j]), A[nd,j].min(), np.percentile(A[oth,j],95), A[oth,j].max(), np.median(A[fine['intpart'],j]) if fine['intpart'] else -9, m6abs[j]))
# margins at num_done: '/' vs top1
SLASH=14
def lp_at5(i,tid):
    r=np.where(tk5[i]==tid)[0]; return float(tl5[i][r[0]]) if len(r) else None
rows=[(i,int(tk5[i][0]),float(tl5[i][0]),lp_at5(i,SLASH)) for i in nd]
print('num_done top1 counts', collections.Counter(r[1] for r in rows).most_common(8))
g=[(r[2]-r[3]) for r in rows if r[3] is not None and r[1]==674]
print("num_done top1='\"' n=%d gap med %.2f p75 %.2f max %.2f"%(len(g),np.median(g),np.percentile(g,75),max(g) if g else -1))
# fwd_6: status margins by group; load tf6 items
it6=json.load(open(W+'/tf6_items.json'))
print('tf6_items n', len(it6), json.dumps(it6[0])[:200])
tk6=np.load(W+'/fwd_6/topk_ids.npy'); tl6=np.load(W+'/fwd_6/topk_logprobs.npy')
def lp6(i,tid):
    n=meta6['n_tokens'][i] if False else None
    r=np.where(tk6[i,-1]==tid)[0]; return float(tl6[i,-1,r[0]]) if len(r) else None
# token ids for status words
for s in ['so','solved','ne','needs','in','infe','un','unbo','clarification']:
    print(repr(s), tok.encode(s,add_special_tokens=False).ids[:4])
```
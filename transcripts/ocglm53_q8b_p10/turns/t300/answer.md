```python
# ground truth: probe_items tag field distribution; tails+margins by that tag; robust retry IO
import json, numpy as np, collections, os, time
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
def jload(p, n=5):
    for k in range(n):
        try: return json.load(open(p))
        except Exception as e:
            if k==n-1: raise
            time.sleep(1.0)
pi=jload(W+'/probe_items.json'); T5=jload(W+'/tf5_texts.json')
pt=[p['tag'] for p in pi]
print('probe_items tags:', collections.Counter(pt).most_common(30))
print('tags-list == probe-items-tag?', pt==list(tags) if len(pt)==len(tags) else 'len differ %d %d'%(len(pt),len(tags)))
# margins by probe-items tag
SLASH,DOT,NUL,Q,NEEDS,S=14,13,2921,674,55245,82
m5=jload(W+'/fwd_5/meta.json'); nt5=np.array(m5['n_tokens'])
last=nt5-1
def top1(i): return int(TK5[i,last[i],0]), float(TL5[i,last[i],0])
def lp5(i,tid):
    ids=TK5[i,last[i]]; lps=TL5[i,last[i]]; r=np.where(ids==tid)[0]
    return float(lps[r[0]]) if len(r) else None
grp=collections.defaultdict(list)
for i,t in enumerate(pt): grp[t].append(i)
for t,idx in sorted(grp.items(), key=lambda kv:-len(kv[1])):
    tops=collections.Counter(top1(i)[0] for i in idx)
    gs=[(top1(i)[1]-lp5(i,SLASH)) for i in idx if lp5(i,SLASH) is not None]
    ns=[(top1(i)[1]-lp5(i,NUL)) for i in idx if lp5(i,NUL) is not None]
    print('%-16s n=%2d top1=%s | gap/=%s gapnull=%s'%(t,len(idx),tops.most_common(4),
        ('%.1f'%np.median(gs)) if gs else 'NA', ('%.1f'%np.median(ns)) if ns else 'NA'))
for t in grp:
    for i in grp[t][:2]:
        t1id,t1lp=top1(i)
        print('%-14s %r top1=%d(%.2f) lp/=%s lpnull=%s'%(t, T5[i][-24:], t1id, t1lp,
          ('%.2f'%lp5(i,SLASH)) if lp5(i,SLASH) is not None else 'NA',
          ('%.2f'%lp5(i,NUL)) if lp5(i,NUL) is not None else 'NA'))
```
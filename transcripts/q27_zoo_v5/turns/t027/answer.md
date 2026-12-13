

```python
# H: fix family map to include tc families (rectangle/system/workrate); re-run per-segment localization
import json, numpy as np
from collections import defaultdict
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
lp=np.load(WORK+'/fwd_3/token_logprobs.npy')
items=json.load(open(WORK+'/tf_items2.json'))
gold_by_id={json.loads(l)['id']:json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')}
def spans_of(c):
    sp={}
    si=c.find('"status"'); svs=c.find('"',si+8); sp['status']=(si,c.find('"',svs+1)+1)
    ai=c.find('"answer"'); d=0
    for k in range(ai,len(c)):
        if c[k]=='{': d+=1
        elif c[k]=='}':
            d-=1
            if d==0: sp['answer']=(ai,k+1); break
    fi=c.find('"facts"'); d=0
    for k in range(fi,len(c)):
        if c[k]=='{': d+=1
        elif c[k]=='}':
            d-=1
            if d==0: sp['facts']=(fi,k+1); break
    ei=c.find('"explanation"'); sp['explanation']=(ei,len(c))
    return sp
def seg_of(s,sp):
    for n in ['status','answer','facts','explanation']:
        a,b=sp[n]
        if a<=s<=b: return n
    return 'json_struct'
acc={k:[] for k in ['status','answer','facts','explanation','json_struct']}
fam_ans=defaultdict(list); view_ans=defaultdict(list)
n_ok=0
for i,it in enumerate(items):
    r=gold_by_id[it['id']]; c=r['gold_response']
    enc=tok.encode(c,add_special_tokens=False); cids=enc.ids; offs=enc.offsets
    nv=int((~np.isnan(lp[i])).sum()); Nc=len(cids)
    if Nc<3 or nv-Nc<10: continue
    sp=spans_of(c); base=nv-Nc
    segtok={k:[] for k in acc}
    for j in range(Nc):
        v=lp[i, base+j]
        if np.isnan(v): continue
        sg=seg_of(offs[j][0],sp); segtok[sg].append(v)
    for k in acc:
        if segtok[k]: acc[k].append(np.mean(segtok[k]))
    if segtok['answer']:
        m=float(np.mean(segtok['answer'])); fam_ans[it['family']].append(m); view_ans[it['view']].append(m)
    n_ok+=1
print('n_ok',n_ok)
print('\n== mean gold-token logprob by SEGMENT (original) ==')
for k in ['json_struct','status','answer','facts','explanation']:
    a=np.array(acc[k]); print(f'  {k:12s} n={len(a):4d}  mean={a.mean():.3f}  med={np.median(a):.3f}  frac(<-5)={(a<-5).mean():.2f}')
print('\n== ANSWER-seg mean logprob by family ==')
for f in sorted(fam_ans):
    a=np.array(fam_ans[f]); print(f'  {f:10s} {a.mean():.3f}  med {np.median(a):.3f}  frac(<-5) {(a<-5).mean():.2f}')
print('\n== ANSWER-seg mean logprob by view ==')
for v in sorted(view_ans):
    a=np.array(view_ans[v]); print(f'  {v:18s} {a.mean():.3f}  med {np.median(a):.3f}')
a=np.array([x for v in fam_ans.values() for x in v])
print('\noverall answer-seg: min %.2f p10 %.2f p50 %.2f max %.2f'%(a.min(),np.percentile(a,10),np.median(a),a.max()))
print('frac answer-seg > -2:', (a>-2).mean(), ' > -5:', (a>-5).mean())
```
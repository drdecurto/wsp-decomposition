

Global mean token logprob improved −3.939 → −3.695 (edited). But I need the **paired, per-item answer-segment** difference (that's the causal target). Let me compare original vs edited per item.

```python
# H: paired per-item answer-segment gold-likelihood: original (fwd_3) vs edited (fwd_4); is the top-8 mined edit helping the answer?
import json, numpy as np
from collections import defaultdict
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
lpO=np.load(WORK+'/fwd_3/token_logprobs.npy')
lpE=np.load(WORK+'/fwd_4/token_logprobs.npy')
items=json.load(open(WORK+'/tf_items2.json'))
gold_by_id={json.loads(l)['id']:json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')}
def spans_of(c):
    sp={}; si=c.find('"status"'); svs=c.find('"',si+8); sp['status']=(si,c.find('"',svs+1)+1)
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
    ei=c.find('"explanation"'); sp['explanation']=(ei,len(c)); return sp
def seg_of(s,sp):
    for n in ['status','answer','facts','explanation']:
        a,b=sp[n]
        if a<=s<=b: return n
    return 'json_struct'
def segmeans(lp):
    out={}
    for i,it in enumerate(items):
        r=gold_by_id[it['id']]; c=r['gold_response']
        enc=tok.encode(c,add_special_tokens=False); offs=enc.offsets; Nc=len(enc.ids)
        nv=int((~np.isnan(lp[i])).sum()); base=nv-Nc
        if Nc<3 or nv-Nc<10: out[it['id']]=None; continue
        sp=spans_of(c); st=defaultdict(list)
        for j in range(Nc):
            v=lp[i,base+j]
            if np.isnan(v): continue
            st[seg_of(offs[j][0],sp)].append(v)
        out[it['id']]={k:(float(np.mean(v)) if v else np.nan) for k,v in st.items()}
    return out
O=segmeans(lpO); E=segmeans(lpE)
# overall answer-seg paired
dO=np.array([O[it['id']]['answer'] for it in items if O[it['id']] and O[it['id']]['answer']==O[it['id']]['answer']])
dE=np.array([E[it['id']]['answer'] for it in items if E[it['id']] and E[it['id']]['answer']==E[it['id']]['answer']])
pairO=np.array([O[it['id']]['answer'] for it in items]); pairE=np.array([E[it['id']]['answer'] for it in items])
mask=~np.isnan(pairO)&~np.isnan(pairE)
print('n paired answer', mask.sum())
print('answer-seg  orig %.3f  edited %.3f  delta %.4f  SE %.4f'%(pairO[mask].mean(),pairE[mask].mean(),(pairE-pairO)[mask].mean(),(pairE-pairO)[mask].std()/np.sqrt(mask.sum())))
print('frac items where edited>orig (answer):', ((pairE-pairO)[mask]>0).mean())
# by family
fam=defaultdict(lambda:([],[[]]))
for it in items:
    o=O[it['id']]['answer'] if O[it['id']] else np.nan
    e=E[it['id']]['answer'] if E[it['id']] else np.nan
    fam[it['family']][0].append(o); fam[it['family']][1].append(e)
print('\n== answer-seg delta by family (edited-orig) ==')
for f in sorted(fam):
    o=np.array(fam[f][0]); e=np.array(fam[f][1]); m=~np.isnan(o)&~np.isnan(e)
    print(f'  {f:10s} orig {o[m].mean():.3f} edited {e[m].mean():.3f} delta {(e-o)[m].mean():+.4f}')
# by view
view=defaultdict(lambda:([],[[]]))
for it in items:
    o=O[it['id']]['answer'] if O[it['id']] else np.nan
    e=E[it['id']]['answer'] if E[it['id']] else np.nan
    view[it['view']][0].append(o); view[it['view']][1].append(e)
print('\n== answer-seg delta by view ==')
for v in sorted(view):
    o=np.array(view[v][0]); e=np.array(view[v][1]); m=~np.isnan(o)&~np.isnan(e)
    print(f'  {v:18s} orig {o[m].mean():.3f} edited {e[m].mean():.3f} delta {(e-o)[m].mean():+.4f}')
```
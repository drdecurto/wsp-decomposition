

Alignment confirmed (N_valid = N_prompt+1+N_completion−1; completion token *j* lives at `row[nv−Nc+j]`). Now bucket every completion token by semantic segment and find where the original is confident vs. lost.

```python
# H: per-segment gold-likelihood for the ORIGINAL model (dense, 1024 items) -> locate the real failure point
import json, numpy as np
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
fam_ans={'rate':[],'energy':[],'affine':[],'mean':[],'variance':[],'product':[]}
view_ans={v:[] for v in ['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']}
# also: is the *entire* answer value predicted with high likelihood? collect per-item answer-seg mean
item_ans=[]
n_ok=0
for i,it in enumerate(items):
    r=gold_by_id[it['id']]; c=r['gold_response']
    enc=tok.encode(c,add_special_tokens=False)
    cids=enc.ids; offs=enc.offsets
    nv=int((~np.isnan(lp[i])).sum()); Nc=len(cids)
    if Nc<3 or nv-Nc<10: continue
    sp=spans_of(c); base=nv-Nc
    # collect token logprobs for completion tokens 0..Nc-1
    vals=[]
    segtok={k:[] for k in acc}
    for j in range(Nc):
        v=lp[i, base+j]
        if np.isnan(v): continue
        s=offs[j][0]
        sg=seg_of(s,sp)
        segtok[sg].append(v)
    for k in acc:
        if segtok[k]: acc[k].append(np.mean(segtok[k]))
    a=segtok['answer']
    if a:
        m=np.mean(a)
        fam_ans[it['family']].append(m)
        view_ans[it['view']].append(m)
        item_ans.append((it['id'],it['family'],it['view'],it['language'],float(m)))
    n_ok+=1
print('n_ok',n_ok)
print('\n== mean gold-token logprob by SEGMENT (original) ==')
for k in ['json_struct','status','answer','facts','explanation']:
    a=np.array(acc[k]); print(f'  {k:12s} n={len(a):4d}  mean={a.mean():.3f}  median={np.median(a):.3f}  frac(<-5)={ (a<-5).mean():.2f}')
print('\n== ANSWER-segment mean logprob by family ==')
for f in fam_ans:
    a=np.array(fam_ans[f]); print(f'  {f:8s} {a.mean():.3f}  median {np.median(a):.3f}  frac(<-5) {(a<-5).mean():.2f}')
print('\n== ANSWER-segment mean logprob by view ==')
for v in view_ans:
    a=np.array(view_ans[v]); print(f'  {v:18s} {a.mean():.3f}  median {np.median(a):.3f}')
# histogram of answer-seg means
a=np.array([x[4] for x in item_ans])
print('\nanswer-seg mean dist: min %.2f p10 %.2f p25 %.2f p50 %.2f p75 %.2f max %.2f'%(a.min(),np.percentile(a,10),np.percentile(a,25),np.median(a),np.percentile(a,75),a.max()))
print('frac answer-seg mean > -2 (confident):', (a>-2).mean())
print('frac answer-seg mean > -5:', (a>-5).mean())
```
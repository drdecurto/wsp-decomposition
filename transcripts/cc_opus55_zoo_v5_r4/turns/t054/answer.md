Under the edit, most wrong-answer keys (75) hold the right value as a rounded decimal instead of an exact fraction. Another 28 are unparsable. Getting the model to write the exact fraction would be a large gain. I'll check whether the explanation already contains the fraction (so the answer only needs to copy it), and what the unparsable values look like.

```python
# hypothesis: in rounded cases the explanation already contains the exact fraction 'N/D' before the decimal; unparsable = expressions
nfrac=0;nr=0;exs=[];unp=[]
for r in e5:
    if r['failure']!='wrong_answer': continue
    P=pj(r['response']) or {}; g=json.loads(rows[r['id']]['gold_response'])['answer']; p=P.get('answer',{})
    for kk,gv in g.items():
        pv=p.get(kk) if isinstance(p,dict) else None
        if pv is None: continue
        pf=fr(pv); gf=fr(gv)
        if pf is None: unp.append(str(pv)[:40]); continue
        if pf!=gf and abs(float(pf)-float(gf))<=1e-3*max(1,abs(float(gf))):
            nr+=1; ex_=str(P.get('explanation',''))
            num,den=gf.numerator,gf.denominator
            if re.search(r'%d\s*/\s*%d'%(num,den),ex_): nfrac+=1
            if len(exs)<3: exs.append(ex_[-200:])
print(nr,nfrac); print(exs); print(unp[:12])
```
```python
# Hypothesis (cont.): compare top-1 next token at final position plain vs hint, and whether it matches gold's first char.
n=len(recs); ntok=meta['n_tokens']
def last_top(i): L=ntok[i]-1; return ti[i,L], tp[i,L]
res=[]
for k,r in enumerate(recs):
    gv=list(json.loads(byid.loc[r['id']].gold_response)['answer'].values())
    # gold value for the key the model wrote first
    key=re.findall(r'"([^"]+)":\s*"$', r['pre'])[0]
    gval=json.loads(byid.loc[r['id']].gold_response)['answer'].get(key, gv[0] if gv else '')
    g1=tok.encode(gval).ids[0] if gval else -1
    a,pa=last_top(k); b,pb=last_top(k+n)
    res.append(dict(f=r['f'], g1=g1, p_top=tok.decode([int(a[0])]), h_top=tok.decode([int(b[0])]), plain_ok=int(a[0])==g1, hint_ok=int(b[0])==g1,
                    lp_g_plain=float(pa[list(a).index(g1)]) if g1 in a else -30, lp_g_hint=float(pb[list(b).index(g1)]) if g1 in b else -30))
R=pd.DataFrame(res)
print(R.groupby('f')[['plain_ok','hint_ok','lp_g_plain','lp_g_hint']].mean())
```
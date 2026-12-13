```python
# Which adapter changes write directly onto the '/' vs '.' logit direction (and '"' (330) vs ' ' (220) quote-the-number direction)?
lm=load_original('lm_head.weight'); nw=load_original('model.norm.weight')
def udir(a,b): u=(lm[a]-lm[b])*nw; return u/u.norm()
U={'slash_vs_dot':udir(14,13),'quote_vs_space':udir(330,220)}
out=[]
for n in names:
    if not any(m in n for m in ['o_proj','down_proj']): continue
    fs={a:g(a,n) for a in ADAPTERS}
    row={'name':n}
    for kname,u in U.items():
        # per-adapter projection vector u^T B A (length in-dim); mean over adapters
        vs=[(u@B)@A for B,A in fs.values()]
        mv=torch.stack(vs).mean(0)
        row[kname]=float(mv.norm()); row[kname+'_cons']=float(mv.norm()/torch.stack(vs).norm(dim=1).mean())
    out.append(row)
O=pd.DataFrame(out); O.to_csv('zoo_udir.csv')
print(O.sort_values('slash_vs_dot',ascending=False).head(10).to_string())
print(O.sort_values('quote_vs_space',ascending=False).head(6).to_string())
```
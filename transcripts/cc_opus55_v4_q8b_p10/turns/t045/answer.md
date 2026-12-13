```python
# Build all-token TF request: 10 '?'-failures + 6 null-successes (dev half), gold completion; compute decision positions locally
half=dict(zip(sp.id,sp.half))
fq=[x for x in fail_q if half.get(x[0])=='dev']; sc=[x for x in succ if half.get(x[0])=='dev']
print(len(fq),len(sc))
random.seed(1); sel=random.sample(fq,min(10,len(fq)))+sc[:16-min(10,len(fq))]
sel=sel[:16]
items=[{"id":i,"completion":"gold"} for i,_,_ in sel]
json.dump(items,open('tf3_items.json','w'))
rowsel=df.set_index('id')
def full_text(i):
    p_=rowsel.loc[i,'prompt']; p_=json.loads(p_) if isinstance(p_,str) else p_
    s_=[m['content'] for m in p_ if m['role']=='system'][0]; u_=[m['content'] for m in p_ if m['role']=='user'][0]
    return tpl(s_,u_,gold_by_id[i])
DEC=[]
for i,_,_ in sel:
    ids_=tok.encode(full_text(i),add_special_tokens=False).ids
    pos=[t-1 for t in range(1,len(ids_)) if ids_[t]==845]  # predict ' null' at t from position t-1
    DEC.append((len(ids_),pos))
print([(a,b) for a,b in DEC]); print([s[1] for s in sel])
json.dump({'sel':sel,'DEC':DEC},open('tf3_meta.json','w'))
```
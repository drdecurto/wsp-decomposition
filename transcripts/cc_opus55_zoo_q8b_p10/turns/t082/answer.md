```python
# Does the fraction instruction (F) shift the first answer token toward the gold fraction's first token vs plain (P)?
D='fwd_8/'; ti=np.load(D+'topk_ids.npy'); tl=np.load(D+'topk_logprobs.npy'); print(ti.shape)
m8=json.load(open('tf8_meta.json')); kind=np.array(m8['kind'])
def lastk(i):  # topk at last position
    row=ti[i]; 
    if row.ndim==2:
        n=len(tok.encode(texts[i]).ids); return row[n-1], tl[i][n-1]
    return row, tl[i]
res=collections.Counter(); lpP=[];lpF=[]
for j,gf in enumerate(m8['gold_first']):
    g1=tok.encode(gf).ids[0]
    for kk,off in (('P',0),('F',1)):
        ids,lps=lastk(3*j+off); top=tok.decode([int(ids[0])])
        res[kk+'_top1gold']+= int(ids[0])==g1
        lp=lps[list(ids).index(g1)] if g1 in ids else -20
        (lpP if kk=='P' else lpF).append(lp)
print(res, 'mean lp gold first P %.2f F %.2f'%(np.mean(lpP),np.mean(lpF)))
for j in range(4):
    for off in (0,1):
        ids,lps=lastk(3*j+off); print(m8['gold_first'][j], off, [(tok.decode([int(t)]),round(float(l),2)) for t,l in zip(ids[:4],lps[:4])])
```
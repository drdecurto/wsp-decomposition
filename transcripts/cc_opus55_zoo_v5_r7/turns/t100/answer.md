```python
# Align completion tokens (greedy outputs => top1 matches) and collect positions: last digit inside facts/answer value
TK=np.load('fwd_10/topk_ids.npy',mmap_mode='r'); TL=np.load('fwd_10/topk_logprobs.npy',mmap_mode='r')
ids_km=[tok.token_to_id(t) for t in ['?km','?h','?Wh','?W']]
ids_km=[tok.encode(s).ids[0] for s in [' km',' h',' Wh',' W']]
pos_bad=[];pos_good=[];pos_expl=[]
for i,it in enumerate(items):
    c=tok.encode(it['completion']).ids; n=M['n_tokens'][i]
    best=None
    for k in range(0,4):
        st=n-k-len(c)
        mt=np.mean([TK[i,st+j-1,0]==c[j] for j in range(1,len(c))])
        if best is None or mt>best[0]: best=(mt,st)
    mt,st=best
    toks=[tok.id_to_token(x) for x in c]
    # track context: are we inside facts/answer object (not explanation)?
    txt=''; 
    for j in range(len(c)-1):
        txt+=tok.decode(c[:j+1]) [len(txt):] if False else ''
    dec=[tok.decode(c[:j+1]) for j in range(len(c))]
    for j in range(len(c)-1):
        if toks[j].isdigit() and not toks[j+1].isdigit() and toks[j+1] not in('.','/'):
            pre=dec[j]; 
            inexp=pre.rfind('"explanation"')>max(pre.rfind('"facts"'),pre.rfind('"answer"'))
            inval=pre.count('"')%2==1
            p=st+j
            if inexp: pos_expl.append((i,p))
            elif inval:
                (pos_bad if c[j+1] in ids_km or not toks[j+1].startswith('"') else pos_good).append((i,p,toks[j+1]))
    if i<2: print(i,round(mt,3),st)
print(len(pos_bad),len(pos_good),len(pos_expl), Counter(x[2] for x in pos_bad).most_common(6), Counter(x[2] for x in pos_good).most_common(4))
```
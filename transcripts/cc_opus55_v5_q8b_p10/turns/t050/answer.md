```python
# Build TF pass: targets (first-key position) vs controls (other key positions, random positions)
random.seed(7)
G1={g['id']:g for g in G}
tf_ids=random.sample(dev512,256)
texts=[]; lab=[]
Q=tok.encode(' "').ids; assert len(Q)==1; Q=Q[0]
for i in tf_ids:
    b=render(byid[i]['prompt']); full=b+G1[i]['response']
    ids_=tok.encode(full).ids; kb=len(tok.encode(b).ids)
    qpos=[j for j in range(kb,len(ids_)) if ids_[j]==Q]
    if len(qpos)<3: continue
    picks=[('tgt',qpos[0]),('key2',qpos[2] if len(qpos)>2 else qpos[1]),('qrand',random.choice(qpos[3:] or qpos[1:])),('rand',random.randrange(kb,len(ids_)-1))]
    for lb,j in picks:
        t=tok.decode(ids_[:j+1],skip_special_tokens=False)
        if tok.encode(t).ids!=ids_[:j+1]: continue
        texts.append(t); lab.append((i,lb,j))
print(len(texts), Counter(l[1] for l in lab), sum(len(tok.encode(t).ids) for t in texts))
print(repr(texts[0][-40:]), repr(texts[1][-40:]))
json.dump(texts,open('tf6_texts.json','w')); json.dump(lab,open('tf6_lab.json','w'))
```
```python
# Build negative controls from explanation-first transcripts (gen_5 EX, gen_7 s0.5/s1): all ' "' key positions after the first
G7a=[json.loads(l) for l in open('gen_7_s0.5.jsonl')]; G7b=[json.loads(l) for l in open('gen_7_s1.jsonl')]
src=[(g['id'],g['response']) for g in G5[128:]]+[(g['id'],g['response']) for g in G7a]+[(g['id'],g['response']) for g in G7b]
random.seed(11); texts8=[]; lab8=[]
for i,resp in src:
    b=render(byid[i]['prompt']); ids_=tok.encode(b+resp).ids; kb=len(tok.encode(b).ids)
    # key positions: ' "' tokens preceded by indentation ' ' token
    kp=[j for j in range(kb+1,len(ids_)) if ids_[j]==Q and tok.decode([ids_[j-1]]).strip()=='' ]
    cand=[('neg_key',j) for j in kp[1:4]]+[('neg_rand',random.randrange(kb,len(ids_)-1))]
    for lb_,j in cand:
        t=tok.decode(ids_[:j+1],skip_special_tokens=False)
        if tok.encode(t).ids!=ids_[:j+1]: continue
        texts8.append(t); lab8.append((i,lb_,j))
print(len(texts8), Counter(l[1] for l in lab8), sum(len(tok.encode(t).ids) for t in texts8))
print(repr(texts8[0][-120:]))
```
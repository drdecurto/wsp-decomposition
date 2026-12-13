```python
# Subsample to fit limits (<=1000 texts, <=500k tokens)
random.seed(3)
idx=list(range(len(texts8))); random.shuffle(idx)
sel=[]; tot=0
for j in idx:
    n_=len(tok.encode(texts8[j]).ids)
    if len(sel)<1000 and tot+n_<500000: sel.append(j); tot+=n_
sel.sort(); T8=[texts8[j] for j in sel]; L8=[lab8[j] for j in sel]
print(len(T8),tot,Counter(l[1] for l in L8))
json.dump(T8,open('tf8_texts.json','w')); json.dump(L8,open('tf8_lab.json','w'))
```
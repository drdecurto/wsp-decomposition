```python
# Hypothesis: raw texts avoid the appended token; build decision-position texts and control texts (an earlier line-start in same response) for selectivity.
texts=[]; tmeta=[]
for (it,m) in zip(items,meta):
    r=byid[it['id']]; pre=it['completion']
    texts.append(build(r,pre)); tmeta.append(m+('dec',))
for (it,m) in zip(items,meta):
    r=byid[it['id']]; pre=it['completion'].rstrip('\n')
    # earlier line boundary: around the middle of the response
    cands=[k.end() for k in re.finditer(r'\n+',pre)]
    cands=[c for c in cands if c<len(pre)-5]
    if not cands: continue
    c=cands[len(cands)//2]
    texts.append(build(r,pre[:c])); tmeta.append(m+('ctl',))
print(len(texts))
e=tok.encode(texts[0],add_special_tokens=False); print(len(e.ids))
json.dump(texts,open(W+'/tf3_texts.json','w')); json.dump(tmeta,open(W+'/tf3_meta.json','w'))
```
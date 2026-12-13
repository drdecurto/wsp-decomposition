```python
# Build TF pass 5 with raw texts so pool='last' sits exactly at the decision / control positions
def raw(r,comp):
    s,u=r['prompt'][0]['content'],r['prompt'][1]['content']
    return f"<|im_start|>system\n{s}<|im_end|>\n<|im_start|>user\n{u}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"+comp
random.seed(1)
dec5=random.sample(pool,256)
texts=[raw(r,'{\n  "') for r in dec5]; kinds=['dec']*256
def cuts(s,pat): return [m.end() for m in re.finditer(pat,s)]
for src,n,kn in ((g3,110,'key_exp'),(o,50,'key_st')):
    for x in random.sample([x for x in src if parse(x['response'])],n):
        s=x['response']; k=cuts(s,r',\n\s*"')
        if k: texts.append(raw(byid[x['id']],s[:random.choice(k)])); kinds.append(kn)
for x in random.sample([x for x in g3+o if parse(x['response'])],60):
    s=x['response']; k=cuts(s,r'\{\n\s+"')[1:]
    if k: texts.append(raw(byid[x['id']],s[:random.choice(k)])); kinds.append('nested')
while len(texts)<512:
    x=random.choice(g3+o); s=x['response']; texts.append(raw(byid[x['id']],s[:random.randint(3,len(s)-1)])); kinds.append('rand')
print(len(texts),Counter(kinds)); print(repr(texts[256][-60:])); print(repr([t for t,k in zip(texts,kinds) if k=='nested'][0][-40:]))
json.dump(texts,open('tf5_texts.json','w')); json.dump({'kinds':kinds,'dec':[r['id'] for r in dec5]},open('tf5_meta.json','w'))
```
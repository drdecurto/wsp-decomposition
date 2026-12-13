```python
# Rebuild prefixes in the model's own pretty-printed style, key order from the prompt
def keys_from(u, label):
    m=re.search(label+r':\s*([^\.\n]+)\.', u); return [k.strip() for k in m.group(1).split(',')]
def pre_answer(r):
    ak=keys_from(r.prompt[1]['content'],'JSON answer keys')
    return '{\n  "status": "solved",\n  "answer": {\n    "'+ak[0]+'": "', ak
def pre_facts(r):
    gj=json.loads(r.gold_response); ak=keys_from(r.prompt[1]['content'],'JSON answer keys'); fk=keys_from(r.prompt[1]['content'],'JSON facts keys')
    body=',\n'.join(f'    "{k}": "{gj["answer"][k]}"' for k in ak)
    return '{\n  "status": "solved",\n  "answer": {\n'+body+'\n  },\n  "facts": {\n    "'+fk[0]+'": "'
cand=[]
for r in A_.itertuples():
    gj=json.loads(r.gold_response)
    if gj['status']!='solved': continue
    try: ak=keys_from(r.prompt[1]['content'],'JSON answer keys'); keys_from(r.prompt[1]['content'],'JSON facts keys')
    except Exception: continue
    if '/' not in str(gj['answer'].get(ak[0],'')): continue
    cand.append(r)
random.seed(3); random.shuffle(cand)
bylang=collections.defaultdict(list)
for r in cand: bylang[r.language].append(r)
sel8=[r for i in range(30) for L_ in sorted(bylang) for r in bylang[L_][i:i+1]][:240]
texts=[];kind=[]
for r in sel8:
    pa,_=pre_answer(r); pf=pre_facts(r)
    texts+=[head(r)+pa, head(r,SUF)+pa, head(r)+pf]; kind+=['P','F','N']
print(len(cand),len(sel8),collections.Counter(r.family for r in sel8), len(bylang))
print(repr(texts[0][-90:])); print(repr(texts[2][-120:]))
print('tokens',sum(len(tok.encode(t).ids) for t in texts))
json.dump(texts,open('tf8_texts.json','w')); json.dump({'ids':[r.id for r in sel8],'kind':kind,'gold_first':[json.loads(r.gold_response)['answer'][pre_answer(r)[1][0]] for r in sel8]},open('tf8_meta.json','w'))
```
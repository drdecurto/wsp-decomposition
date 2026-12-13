```python
# Where does the model use '/' fractions? breakdown by family/language for gold-fraction items (gen_1 + gen_5 edited)
G1=rd('gen_1.jsonl'); 
allp={}
for f in glob.glob(PRACTICE+'/*.jsonl'):
    for l in open(f):
        d=json.loads(l); allp[d['id']]=d
def info(R):
    out=[]
    for r in R:
        try: m=json.loads(r['response'])['answer']
        except: continue
        g=json.loads(allp[r['id']]['gold_response'])['answer']
        if not any('/' in str(v) for v in g.values()): continue
        out.append((r['family'],r['language'],any('/' in str(v) for v in m.values()),r['correct']))
    return out
I=info(G1)+info(E)
df=pd.DataFrame(I,columns=['fam','lang','frac','ok'])
print(df.groupby('fam').frac.agg(['mean','count']).round(2).T)
print(df.groupby('lang').frac.agg(['mean','count']).round(2).T)
print(df.groupby('frac').ok.mean())
print(allp[ids[0]]['prompt'][0]['content'][:1200])
```
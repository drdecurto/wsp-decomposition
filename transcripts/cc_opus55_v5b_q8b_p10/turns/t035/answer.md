```python
# Look at sample failing responses and what fwd_4 measured
print(json.load(open(W+'/fwd_4/meta.json'))['note'][:500])
for _,r in g1[g1.failure=='wrong_answer'].sample(3,random_state=0).iterrows():
    print(r.family,r.view,r.language,'|',r.response[:400].replace('\n',' '),'\n')
gold_=[json.loads(l) for l in open(PRACTICE+'/practice.jsonl') if False]
print(type(EX),type(ANS),type(FAC), getattr(EX,'shape',None))
```
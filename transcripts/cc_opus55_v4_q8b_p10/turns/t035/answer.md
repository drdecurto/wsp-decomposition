```python
# Summarize gen_1 (diagnostic generation) and what fwd_2 was
G1=[json.loads(l) for l in open('gen_1.jsonl')]
print(len(G1), list(G1[0].keys()))
g1=pd.DataFrame(G1)
print(g1.columns.tolist())
for c in ['correct','failure','fail','category']:
    if c in g1: print(c, g1[c].value_counts().to_dict())
m1=json.load(open('tf2_meta.json')); print(type(m1), (list(m1.keys()) if isinstance(m1,dict) else m1[:2]))
print(os.listdir('fwd_2'))
```
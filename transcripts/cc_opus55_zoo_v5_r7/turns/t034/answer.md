```python
# Reconstruct diagnosis from gen_1 (original baseline): failure categories by view
G1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
print(G1[0].keys())
import collections
print({k:(str(v)[:150]) for k,v in G1[0].items() if k not in('text','response')})
dfg=pd.DataFrame([{k:v for k,v in r.items() if not isinstance(v,(dict,list)) and k not in('text','response')} for r in G1])
print(dfg.columns.tolist()); print(dfg.head(2).T)
```
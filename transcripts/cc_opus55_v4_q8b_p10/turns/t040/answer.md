```python
# What was fwd_2? inspect meta and one text tail
fm=json.load(open('fwd_2/meta.json')); print({k:(v if len(str(v))<200 else str(v)[:200]) for k,v in fm.items()})
T2=json.load(open('tf2_texts.json')); print(len(T2), type(T2[0]))
t=T2[0] if isinstance(T2[0],str) else json.dumps(T2[0]); print(t[-400:])
print(Counter(c for _,c in m1))
print(np.load('fwd_2/hidden_L20.npy').shape, np.load('fwd_2/token_logprobs.npy').shape)
```
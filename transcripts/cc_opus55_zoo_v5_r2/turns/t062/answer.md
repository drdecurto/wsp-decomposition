```python
# Inspect fwd_4 (TF raw texts, last-token mlp_act/hidden at tags P1,P2,P3,Pin) to find L35/L34 neurons selective for P1 (key-open right after status)
m=json.load(open('fwd_4/meta.json')); tags=json.load(open('tf4_tags.json'))
print({k:(v if not isinstance(v,(list,dict)) else type(v).__name__) for k,v in m.items()})
print(os.listdir('fwd_4')[:20]); print(type(tags), (tags[:8] if isinstance(tags,list) else list(tags)[:5]))
txt=json.load(open('tf4_texts.json')); print(len(txt)); print(repr(txt[0][-200:]))
```
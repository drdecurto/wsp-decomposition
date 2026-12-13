```python
# Inspect fwd_4 contents and tags to reuse for direct-logit attribution of adapter deltas
m4=json.load(open('fwd_4/meta.json')); print({k:(v if not isinstance(v,list) or len(v)<10 else len(v)) for k,v in m4.items()})
print(os.listdir('fwd_4')[:20])
tags=json.load(open('tf4_tags.json')); print(type(tags), len(tags), tags[:8] if isinstance(tags,list) else list(tags)[:5])
t4=json.load(open('tf4_texts.json')); print(len(t4)); print(repr(t4[0][-300:]))
```
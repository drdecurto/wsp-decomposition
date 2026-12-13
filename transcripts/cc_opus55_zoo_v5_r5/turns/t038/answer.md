```python
# Do tf3 texts contain the derivation-first suffix? compare with prompts_derive.json
pd_=json.load(open('prompts_derive.json')); print(type(pd_), len(pd_)); 
s=pd_[0] if isinstance(pd_,list) else list(pd_.values())[0]; print(repr(s[-250:]))
print(repr(texts[1][-500:-60]))
print(open('notes.md').read()[:1500])
```
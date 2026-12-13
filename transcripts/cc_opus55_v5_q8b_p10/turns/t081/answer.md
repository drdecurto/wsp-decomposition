```python
# Prepare final confirmation: strength 1.5, held-out problems not used in sweep/diagnosis
sp=json.load(open('splits.json')); print({k:(len(v) if hasattr(v,'__len__') else v) for k,v in sp.items()})
```
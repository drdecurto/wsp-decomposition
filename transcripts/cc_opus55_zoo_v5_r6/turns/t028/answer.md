```python
# Answer string format in original diag1: fraction / integer / decimal, and correctness
def fmt(v):
    s=str(v)
    return 'frac' if '/' in s else 'dec' if '.' in s else 'int'
cc=collections.Counter()
for x in g1:
    try: a=json.loads(x['response'])['answer']
    except: continue
    if not isinstance(a,dict) or not a: continue
    f=sorted(set(fmt(v) for v in a.values())); cc[(tuple(f),x['correct'])]+=1
print(cc)
```
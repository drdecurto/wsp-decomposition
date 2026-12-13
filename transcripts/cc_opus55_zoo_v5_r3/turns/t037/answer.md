```python
# Is the placeholder a literal '?' or a non-ASCII string mangled by display? Print code points
vals=collections.Counter()
for x in g:
    if x['view']!='boundary': continue
    p=parse(x['response']); gold=json.loads(byid[x['id']]['gold_response'])
    if not p or not isinstance(p.get('facts'),dict): continue
    for k,v in gold['facts'].items():
        if v is None:
            pv=p['facts'].get(k)
            if isinstance(pv,str): vals[(pv.encode('unicode_escape').decode(), x['language'])]+=1
print(vals.most_common(20))
```
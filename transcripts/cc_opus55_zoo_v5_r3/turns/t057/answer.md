```python
# Non-boundary wrong_facts in pass1: what mismatches?
cnt=collections.Counter(); ex=[]
for x in g:
    if x['failure']!='wrong_facts' or x['view']=='boundary': continue
    p=parse(x['response']); gold=json.loads(byid[x['id']]['gold_response'])['facts']
    if not p: continue
    for k,v in gold.items():
        pv=p.get('facts',{}).get(k,'MISSING')
        try: same = (v is None and pv is None) or (v is not None and pv is not None and __import__('fractions').Fraction(str(pv))==__import__('fractions').Fraction(v))
        except Exception: same=False
        if not same: cnt[(x['family'],k)]+=1; ex.append((k,v,pv,x['view']))
print(cnt.most_common(10)); print(ex[:12])
```
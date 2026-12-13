```python
# wrong_facts types in diag1
def facts_diff(x):
    try: m=json.loads(x['response'])['facts']
    except: return ['parse']
    g=json.loads(byid.loc[x['id'],'gold_response'])['facts']; out=[]
    for k,gv in g.items():
        mv=m.get(k,'MISSING')
        if gv is None:
            if mv is not None: out.append(f'null->{str(mv)[:6]}')
        else:
            if mv=='MISSING' or mv is None: out.append('missing')
            elif tofr(mv)!=tofr(gv) and str(mv)!=str(gv): out.append(f'val:{str(mv)[:10]} vs {gv}')
    if set(m)-set(g): out.append('extra:'+','.join(set(m)-set(g)))
    return out
c=collections.Counter()
for x in g1:
    if x['failure']=='wrong_facts':
        d=facts_diff(x); c[d[0].split(':')[0][:12] if d else 'none']+=1
print(c)
print([facts_diff(x) for x in g1 if x['failure']=='wrong_facts'][:12])
```
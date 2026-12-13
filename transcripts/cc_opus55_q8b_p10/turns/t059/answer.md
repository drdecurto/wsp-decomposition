```python
# Quantify '?' vs null in boundary facts (orig vs edited) and in gen_1
def qstat(G):
    c=collections.Counter()
    for g in G:
        if g['view']!='boundary': continue
        try: o=json.loads(g['response']); fv=list(o['facts'].values())
        except Exception: c['parse']+=1; continue
        c['q' if '?' in [str(x) for x in fv] else ('null' if None in fv else 'none')]+=1
        c[('correct',g['correct'])]+=1
    return dict(c)
print('orig7',qstat(O7.values())); print('edit7',qstat(E7)); print('gen1',qstat(G1))
```
```python
# How common is '"?"' for missing facts in boundary responses, and status when so
b=[x for x in g if x['view']=='boundary']
cnt={}
for x in b:
    r=parse(x['response']); 
    if not r: cnt['nojson']=cnt.get('nojson',0)+1; continue
    fv=list((r.get('facts') or {}).values())
    k=('q' if '?' in [str(v) for v in fv] else ('null' if None in fv else 'none'), r.get('status'), x['correct'])
    cnt[k]=cnt.get(k,0)+1
for k,v in sorted(cnt.items(),key=lambda z:-z[1]): print(k,v)
```
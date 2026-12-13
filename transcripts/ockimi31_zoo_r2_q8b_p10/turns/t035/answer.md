```python
# Correct the confirmation split bookkeeping and summarize untouched-group performance.
print('gen1 keys',rows1[0].keys())
sp=json.load(open(work+'/split_groups.json'))
print({k:(len(v),v[:3]) for k,v in sp.items()})
pc=json.load(open(work+'/panel_confirm.json'))
print('confirm sample',pc[:3], 'is group?',pc[0] in {r['group_id'] for r in prac})
dev_groups=set(sp['dev']); conf_groups=set(sp.get('confirm',sp.get('confirmation',[])))
print('initial by groups',collections.Counter('dev' if r['group_id'] in dev_groups else 'confirm' if r['group_id'] in conf_groups else 'other' for r in rows1))
for label,rr in [('dev',[r for r in rows1 if r['group_id'] in dev_groups]),('confirm',[r for r in rows1 if r['group_id'] in conf_groups])]:
    if not rr: continue
    print(label,len(rr),np.mean([r['correct'] for r in rr]),collections.Counter(r['failure'] for r in rr))
    d=[]
    for r in rr:
        p=pby[r['id']]; x=parse(r)
        d.append({'view':p['view'],'family':p['family'],'correct':r['correct'],'decimal':bool(x and any(isinstance(v,str) and '.' in v for v in (x.get('answer') or {}).values())),'qfact':bool(x and isinstance(x.get('facts'),dict) and any(v=='?' for v in x['facts'].values()))})
    print(pd.DataFrame(d).groupby('view').agg({'correct':['mean','count'],'decimal':'sum','qfact':'sum'}).to_string())
print('a4 fixes/breaks/cuts by view')
print(pd.DataFrame([{'view':r['view'],'fix':g4[r['id']]['correct'] and not r['correct'],'break':r['correct'] and not g4[r['id']]['correct'],'cut4':g4[r['id']]['failure']=='cut_at_max_tokens'} for r in g0.values()]).groupby('view')[['fix','break','cut4']].sum())
```
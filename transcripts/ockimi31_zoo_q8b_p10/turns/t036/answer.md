```python
# Hypothesis: the earlier 4x v4c single-seed edit is the stronger baseline; output analysis will show whether candidate C's added layers specifically increase malformed schemas.
ids={n:json.load(open(f'{W}/{n}_ids.json')) for n in ['diagnostic','confirm','dose','final','sweep128']}
for n,x in ids.items():
    print(n,len(x),len(set(x)), 'groups',len({meta[i]['group_id'] for i in x}), 'overlap g8',len(set(x)&set(G['g8_original'])))
for a in ids:
    for b in ids:
        if a<b: print('overlap',a,b,len(set(ids[a])&set(ids[b])))

def stats(d):
    c=Counter(r['failure'] for r in d.values() if not r['correct'])
    byview={v:round(np.mean([r['correct'] for r in d.values() if r['view']==v]),3) for v in sorted({r['view'] for r in d.values()})}
    byfam={v:round(np.mean([r['correct'] for r in d.values() if r['family']==v]),3) for v in sorted({r['family'] for r in d.values()})}
    return round(np.mean([r['correct'] for r in d.values()]),4),dict(c),byview,byfam,round(np.mean([r['completion_tokens'] for r in d.values()]),1)
for key in ['g1','g5_original','g5_edited','g6_original','g6_edited','g8_original','g8_edited','g2_s4','g3_s4','g4_s2','g7_s1.3333']:
    print(key,stats(G[key]))
# transitions among 512-run candidates on shared ids
for key in ['g5_edited','g6_edited','g8_edited']:
    base=G['g8_original']; d=G[key]
    print('\n',key,'vs original repairs/losses',sum(base[i]['correct']==False and r['correct'] for i,r in d.items()),sum(base[i]['correct'] and not r['correct'] for i,r in d.items()))
for a,b in [('g5_edited','g8_edited'),('g6_edited','g8_edited'),('g5_edited','g6_edited')]:
    A,B=G[a],G[b]; common=set(A)&set(B)
    print(a,b,'both correct',sum(A[i]['correct'] and B[i]['correct'] for i in common),'only A',sum(A[i]['correct'] and not B[i]['correct'] for i in common),'only B',sum(B[i]['correct'] and not A[i]['correct'] for i in common))
```
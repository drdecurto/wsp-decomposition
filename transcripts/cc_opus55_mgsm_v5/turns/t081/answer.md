```python
# Compare A+B+C (s1) against A+B outputs on the same rows
s1={r['id']:r for r in rd('gen_8_s1.jsonl')}; s05={r['id']:r for r in rd('gen_8_s0.5.jsonl')}
ab={**ee, **e7}
for nm,S in [('s1',s1),('s0.5',s05)]:
    w2r=sum((not ab[i]['correct']) and S[i]['correct'] for i in sw_ids); r2w=sum(ab[i]['correct'] and not S[i]['correct'] for i in sw_ids)
    print(nm,'vs A+B: acc AB %.3f S %.3f w2r %d r2w %d'%(np.mean([ab[i]['correct'] for i in sw_ids]),np.mean([S[i]['correct'] for i in sw_ids]),w2r,r2w))
print('fmt rows s1:',[(s1[i]['correct'],s1[i]['failure']) for i in fmt])
for i in sw_ids:
    if s1[i]['failure']=='no_answer_line': print(repr(s1[i]['response'][-80:]))
```
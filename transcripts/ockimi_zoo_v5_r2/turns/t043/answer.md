```python
# Audit the surprising strength-3 result and choose the final candidate before the one remaining paired confirmation pass.
for s in ['1','2','3','-2']:
    rs=loadgen('gen_9_s'+s+'.jsonl')
    print('\nstrength',s,'finish',Counter(r['finish_reason'] for r in rs),'tokens',np.mean([r['completion_tokens'] for r in rs]),'correct',sum(r['correct'] for r in rs))
    print('sample failures',[(r['failure'],r['response'][:140].replace('\n',' ')) for r in rs if not r['correct']][:5])
    print('correct samples',[(r['view'],r['response'][:140].replace('\n',' ')) for r in rs if r['correct']][:3])
# Cross-set paired results table for all sweeps.
for k in [3,6,7,9]:
    o={r['id']:r for r in loadgen(f'gen_{k}_original.jsonl')}
    print('\npass',k)
    for p in sorted(glob.glob(f'gen_{k}_s*.jsonl')):
        n={r['id']:r for r in loadgen(p)}
        wr=sum(not o[i]['correct'] and n[i]['correct'] for i in o)
        rw=sum(o[i]['correct'] and not n[i]['correct'] for i in o)
        print(os.path.basename(p),sum(r['correct'] for r in n.values()),'wr/rw',wr,rw,'cut',sum(r['finish_reason']!='stop' for r in n.values()))
# Compare responses at strengths 2 and 3 by view and family; identify whether invalid JSON is just truncation or repetitive corruption.
rs3=loadgen('gen_9_s3.jsonl')
print('strength3 by family',tab(rs3,'family'))
print('strength3 by language',tab(rs3,'language'))
print('invalid finish/tokens',Counter((r['finish_reason'],r['completion_tokens']//100) for r in rs3 if r['failure']=='invalid_json'))
# Inspect exact changes in failures between consensus 2 and 3.
o={r['id']:r for r in loadgen('gen_9_s2.jsonl')}
for r in rs3:
    if r['correct']!=o[r['id']]['correct']:
        print(r['id'],r['language'],r['view'],r['family'],'2:',o[r['id']]['correct'],o[r['id']]['failure'],'3:',r['correct'],r['failure'])
```
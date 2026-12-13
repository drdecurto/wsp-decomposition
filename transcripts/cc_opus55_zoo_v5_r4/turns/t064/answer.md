On transfer families the gain is mixed. System improves a lot (0.56→0.89) but rectangle collapses (0.66→0.32). Next I'll look at the rectangle failures.

```python
# Hypothesis: rectangle regression has one dominant failure mode (e.g. facts/answer mis-copy under reordered keys)
ob={x['id']:x for x in o}
R=[x for x in e if x['family']=='rectangle' and not x['correct'] and ob[x['id']]['correct']]
print(len(R), collections.Counter(x['failure'] for x in R), collections.Counter(x['view'] for x in R))
gold={r['id']:r for r in rows if r['id'] in tcs}
for x in R[:3]:
    print('GOLD',gold[x['id']]['gold_response'][:250]); print('EDIT',x['response'][:300]); print('ORIG',ob[x['id']]['response'][:200]); print('--')
```
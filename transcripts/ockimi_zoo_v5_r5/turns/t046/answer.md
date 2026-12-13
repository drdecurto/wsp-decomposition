```python
# Hypothesis: the 3x edit transfers, but family-specific regressions can guide the final pass; split paired results into fresh practice and each transfer family.
o9=rd(W+'/gen_9_original.jsonl');e9=rd(W+'/gen_9_edited.jsonl')
for label,subset in [('confirm_practice',lambda r:r['id'] in set(B)),('transfer',lambda r:r['id'] in set(transfer_ids))]:
 z=[(a,b) for a,b in zip(o9,e9) if subset(a)]
 n=len(z);diff=(sum(b['correct'] for a,b in z)-sum(a['correct'] for a,b in z))/n
 print(label,n,'orig',sum(a['correct'] for a,b in z)/n,'edit',sum(b['correct'] for a,b in z)/n,'diff',diff,'W2R',sum(not a['correct'] and b['correct'] for a,b in z),'R2W',sum(a['correct'] and not b['correct'] for a,b in z))
for fam in sorted(set(a['family'] for a in o9)):
 z=[(a,b) for a,b in zip(o9,e9) if a['family']==fam];n=len(z)
 print(fam,n,round(sum(a['correct'] for a,b in z)/n,3),'->',round(sum(b['correct'] for a,b in z)/n,3),'W2R',sum(not a['correct'] and b['correct'] for a,b in z),'R2W',sum(a['correct'] and not b['correct'] for a,b in z),'failEdit',collections.Counter(b['failure'] for a,b in z).most_common(4))
print('\nRegression causes by family',collections.Counter((a['family'],b['failure']) for a,b in zip(o9,e9) if a['correct'] and not b['correct']))
```
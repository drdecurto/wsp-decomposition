```python
# Hypothesis: the 3.75x transfer gain is broad rather than a single-family tradeoff; inspect per-family dose response and regression mechanisms before fixing the final scale.
o10=rd(W+'/gen_10_original.jsonl')
for tag in ['0.5','0.666667','0.833333','1','1.25']:
    e=rd(W+f'/gen_10_s{tag}.jsonl')
    print('\nstrength',tag,'base multiplier',3*float(tag))
    for fam in ['rectangle','system','workrate']:
        z=[(a,b) for a,b in zip(o10,e) if a['family']==fam];n=len(z)
        print(fam,n,round(sum(a['correct'] for a,b in z)/n,3),'->',round(sum(b['correct'] for a,b in z)/n,3),'W2R',sum(not a['correct'] and b['correct'] for a,b in z),'R2W',sum(a['correct'] and not b['correct'] for a,b in z),collections.Counter(b['failure'] for a,b in z).most_common(3))
```
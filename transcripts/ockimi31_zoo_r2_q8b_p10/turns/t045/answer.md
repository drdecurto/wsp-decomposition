```python
# Fix metadata serialization and record the causal evidence so far.
for m in meta8: m['retained_single_seed']=float(m['retained_single_seed'])
json.dump(meta8,open(work+'/edit8_consensus_meta.json','w'),indent=2)
with open(work+'/notes.md','a') as f:
    f.write('''\n## Edit5 contrast, pass7\nSame-init mined-random contrast at the eight edit4 loci: no gain at a=1,2,4; a=-2 -2.34pp. Reject curriculum contrast; full learned delta, not the small curriculum-specific residual, carries the boundary repair.\n\n## Edit8 current\nProjected edit4 v2_mined deltas onto rank-8 output directions reproducible across three mined and three v4 seeds. Retains 89-96% squared delta energy (norm retention 96-98%). Tests whether removing seed-specific output noise preserves the a=4 boundary/null and exact-answer gains with less disruption.\n''')
print('saved',edited())
print(pd.DataFrame(meta8).to_string(index=False))
```
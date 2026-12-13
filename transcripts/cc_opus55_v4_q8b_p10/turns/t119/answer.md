```python
# Fresh confirmation set (conf half, unused), 64/view, for final 'both' pass on the combined edit
used2=used|set(sw)|set(ids9)
conf2=gold[(gold.half=='conf')&(~gold.index.isin(used2))]
ids10=list(conf2.groupby('view',group_keys=False).apply(lambda d:d.sample(64,random_state=10)).index)
json.dump(ids10,open(f'{W}/conf10_ids.json','w'))
open(f'{W}/notes.md','a').write("""
- gen_9 CONFIRM combined (L30 negate col 10611 + L28 editB s3), 512 fresh conf: orig 9.8 -> 13.5, paired +3.71 +/- 0.84, w2r 19 r2w 0. 14/19 w2r = decimal->exact fraction (frac use 42->61). Boundary .25->.33. Saved best_2/ (CURRENT BEST).
- Pass 10: same edit 'both' on conf10_ids.json (another fresh 512).
""")
len(ids10)
```
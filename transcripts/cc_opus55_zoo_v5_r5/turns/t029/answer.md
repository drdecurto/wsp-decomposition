```python
# Hypothesis: consensus L35 down_proj change (rank-8) flips the first key to 'facts' and induces derivation-first; save it and sweep strengths
Dr=(U[:,:8]*Sv[:8])@Vh[:8]
save_edit(n35, W35+Dr)
used=set(ids)
pool=P[~P.id.isin(used)]
sw=pool.groupby('view').sample(16,random_state=2)
json.dump(list(sw.id),open('sweep1.json','w'))
open('notes.md','w').write("""# notes
- cwd is work dir. splits.json: tune/hold groups.
- pass1 original 512 (diag1.json, 384 practice tune + 128 transfer): acc 22.9%. failures mostly wrong_answer (298), answer emitted first (status->answer) without derivation.
- pass2 same prompts + suffix asking explanation-first derivation: 37.7% (+15pt) -> derivation-first helps.
- pass3 TF: (items get extra end token -> 'last' pool wrong for items; use texts!). All 13 adapters' L35 down_proj delta push first key toward 'facts' (vs 'status') by 11-16 nats at first-key position. Mean delta rank-2 dominated (97% energy in top8), rel norm 0.29%.
- plain gap facts vs status at first key ~ -29 nats.
""")
print(edited())
```
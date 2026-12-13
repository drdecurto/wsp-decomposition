```python
# Sample 512 held-out problems (hold groups, all families incl. variance/product), set strength 1.5
P_rows=[json.loads(l) for l in open(f'{PRACTICE}/practice.jsonl')] if 'P_rows' not in globals() else P_rows
hold=set(sp['hold']); cand=[r['id'] for r in P_rows if r['group_id'] in hold]
rng=np.random.default_rng(1); ids=list(rng.choice(cand,512,replace=False))
json.dump(ids,open('hold512.json','w'))
save_edit('model.layers.24.mlp.down_proj.weight', Wd+1.5*dW)
print(len(cand), Counter(r['family'] for r in P_rows if r['id'] in set(ids)))
open('notes.md','a').write("\n- pass9 sweep steer24 on sweep128: acc orig .211; s.5 .211, s1 .211, s2 .234 (+2.3+-4.2). wrong_answer 82->78->75->53, fraction-format answers 9%->38% at s2 (mechanism confirmed), but cut_at_max 0->22 at s2 (digit '000' loops), boundary drops.\n- pass10 plan: 'both' on hold512.json at s=1.5. Keep only if clearly > SE, else drop all edits.\n")
```
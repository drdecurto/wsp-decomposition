```python
# pass-9 set: 512 train-family rows not previously run (groups may overlap; ok for confirmation of order-flip effect)
ran=set(used)|set(ids)|set(conf.id)
for f in ['gen_1_original.jsonl','gen_3.jsonl','gen_6_original.jsonl']:
    ran|={r['id'] for r in rd(f)}
c3=df[df.family.isin(['rate','energy','affine','product'])&~df.id.isin(ran)&(df.view!='units')]
p9=c3.sample(512,random_state=11); json.dump(p9.id.tolist(),open('conf9_ids.json','w'))
print(p9.family.value_counts().to_dict(), p9.language.nunique())
with open('notes.md','a') as f: f.write("- pass8 both (512, mostly holdout mean/variance, saved 3x): 0.2%->2.5% (+2.3 se0.67, 12 w->r, 0 r->w); side effect: solved->needs_clarification 16->83 on variance.\n")
```
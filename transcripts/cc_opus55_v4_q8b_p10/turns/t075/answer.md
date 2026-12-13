```python
# Write TF items file: prefixes as completions, last-token pooling
items=[{"id":r.id,"completion":r.prefix} for r in D.itertuples()]
json.dump(items,open('tf6_items.json','w')); D.drop(columns=['prefix']).to_csv('tf6_meta.csv',index=False)
open('notes.md','a').write("""
- gen_5 CONFIRM (512 conf held-out): orig 15.2% -> edited 17.6%, paired +2.34 +/- 0.67, w2r 12 r2w 0. boundary .16->.33.
- NEW lever: wrong_answer mostly decimals. When model writes '/' fraction for gold-fraction items it's 73% correct vs 7% for decimals; 70/512 fail only due to decimal approx. Fraction use: zh 33%, de/pt/ar ~0.
- tf6: 789 prefixes ending at '"' before first answer value (74 frac), last-token hidden+mlp_act -> find decimal-vs-fraction neurons.
""")
```
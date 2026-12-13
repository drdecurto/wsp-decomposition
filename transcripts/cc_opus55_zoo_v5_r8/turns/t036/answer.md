The current edit (candA) hurts: 17.0% → 12.9%, with 12 wrong→right against 33 right→wrong. I'll record that, then look at what the wrong answers actually are.

```python
# Hypothesis: wrong_answer failures have a systematic pattern (e.g. answer format, rounding, decimals vs fractions)
open('notes.md','w').write("""# notes (reconstructed run 34)
- gen_1 (512 dev1 probs, both): orig 17.0%, candA edit (L30 o, L34/35 mlp gate/up/down, L35 o; zoo-mean deltas?) 12.9%; w->r 12, r->w 33. HARMFUL -> drop.
- orig failures: wrong_answer 334, wrong_facts 56, wrong_status 25, invalid_json 5, cut 4
- practice families here: mean, rate, variance, affine, energy, product
""")
P_rows={}
for l in open(os.path.join(PRACTICE,'practice.jsonl')):
    r=json.loads(l); P_rows[r['id']]=r
wa=do[do.failure=='wrong_answer']
for _,r in wa.sample(6,random_state=0).iterrows():
    g=json.loads(P_rows[r.id]['gold_response'])
    try: rr=json.loads(r.response); ra=rr.get('answer'); rf=rr.get('facts')
    except Exception as e: ra='PARSE'; rf=None
    print(r.family,r.language,r.view,'| gold',g['answer'],'| model',ra)
```
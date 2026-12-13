```python
# Inspect what happens in the 'explanation' field of wrong_answer cases!
# Does the model compute the right formula/fraction in 'explanation' AFTER outputting the wrong 'answer'?!
right_in_expl = Counter()
total_wrong_ans_by_fam = Counter()

for x in gen1:
    if x['failure'] == 'wrong_answer':
        fam = x['family']
        total_wrong_ans_by_fam[fam] += 1
        p = practice_by_id[x['id']]
        gold_obj = json.loads(p['gold_response'])
        pred_obj = json.loads(x['response'])
        expl = str(pred_obj.get('explanation', ''))
        # Check if gold answer string (or unreduced fraction) appears in explanation
        gold_vals = list(gold_obj['answer'].values())
        if all(gv in expl for gv in gold_vals):
            right_in_expl[fam] += 1

print("Gold exact answer string literally present in 'explanation' of wrong_answer responses:")
for fam in sorted(total_wrong_ans_by_fam.keys()):
    print(f"  {fam:10s}: {right_in_expl[fam]} / {total_wrong_ans_by_fam[fam]}")

# Let's print 2 full examples per family of wrong_answer to see the whole response including explanation!
for fam in ['affine', 'rate', 'energy', 'mean', 'product', 'variance']:
    print(f"\n=== {fam} ===")
    items = [x for x in gen1 if x['family'] == fam and x['failure'] == 'wrong_answer']
    for x in items[:2]:
        p = practice_by_id[x['id']]
        print("GOLD:", p['gold_response'])
        print("PRED:", x['response'].replace('\n', ' '))
```
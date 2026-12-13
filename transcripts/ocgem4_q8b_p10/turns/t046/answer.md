```python
# Check the END of the 'explanation' field in wrong_answer responses!
# Earlier we printed [:280], which cut off the end of 'explanation'!
# Let's see if the model computes the exact fraction/number at the end of 'explanation'!
import re

expl_has_exact_num = Counter()
for x in gen1:
    if x['failure'] == 'wrong_answer':
        fam = x['family']
        p = practice_by_id[x['id']]
        gold_obj = json.loads(p['gold_response'])
        pred_obj = json.loads(x['response'])
        expl = str(pred_obj.get('explanation', ''))
        gold_vals = [Fraction(v) for v in gold_obj['answer'].values()]
        # Find all numbers or fractions a/b in expl
        tokens_in_expl = re.findall(r'\d+\s*/\s*\d+|\d+', expl)
        expl_fracs = set()
        for t in tokens_in_expl:
            try:
                expl_fracs.add(Fraction(t.replace(' ', '')))
            except Exception:
                pass
        if all(gv in expl_fracs for gv in gold_vals):
            expl_has_exact_num[fam] += 1

print("Exact gold rational value (reduced or unreduced a/b or int) appears in 'explanation' of wrong_answer:")
for fam in sorted(total_wrong_ans_by_fam.keys()):
    print(f"  {fam:10s}: {expl_has_exact_num[fam]} / {total_wrong_ans_by_fam[fam]}")

# Print full explanation of 2 examples per family for energy, mean, product, variance, rate
for fam in ['rate', 'energy', 'mean', 'product', 'variance']:
    print(f"\n=== FULL EXPLANATION: {fam} ===")
    items = [x for x in gen1 if x['family'] == fam and x['failure'] == 'wrong_answer' and x['language'] == 'en']
    for x in items[:2]:
        p = practice_by_id[x['id']]
        gold_obj = json.loads(p['gold_response'])
        pred_obj = json.loads(x['response'])
        print("GOLD ANS:", gold_obj['answer'], "FACTS:", gold_obj['facts'])
        print("PRED ANS:", pred_obj.get('answer'), "EXPL:", pred_obj.get('explanation')[:350])
```
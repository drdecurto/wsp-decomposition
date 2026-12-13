```python
# Hypothesis: Look closely at the full `explanation` text in gen_1 across families!
# Notice in energy above: `explanation` says: "The usable capacity is calculated as 9900 * 4/5 = 7920 Wh. Dividing this by the constant load of 17 W gives 7920/17..."!
# Let's check how often `explanation` in gen_1 ALREADY contains the exact correct answer or exact intermediate steps across all 6 families!
import re

for fam in ['affine', 'rate', 'energy', 'mean', 'product', 'variance']:
    items = [g for g in gen1 if g['family'] == fam and g['expected_status'] == 'solved']
    gold_in_expl = 0
    num_in_expl = 0
    for g in items:
        p = practice_by_id[g['id']]
        gold = json.loads(p['gold_response'])
        ans_vals = list(gold['answer'].values())
        resp = g['response']
        try:
            pred = json.loads(resp)
            expl = str(pred.get('explanation', ''))
        except:
            expl = resp
        # Check if gold answer string (or numerator) appears in explanation
        if all(str(v) in expl for v in ans_vals):
            gold_in_expl += 1
        elif any(str(v).split('/')[0] in expl for v in ans_vals):
            num_in_expl += 1
    print(f"{fam:10s}: total solved={len(items):3d}, currently_correct={sum(g['correct'] for g in items):2d}, exact_gold_in_expl={gold_in_expl:2d}, numerator_in_expl={num_in_expl:2d}")
```
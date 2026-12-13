```python
# Reload gen_1 and practice_by_id after kernel restart, and inspect explanations of wrong_answer cases
from collections import Counter, defaultdict
from fractions import Fraction

gen1 = [json.loads(line) for line in open("gen_1.jsonl")]
practice_by_id = {}
with open(os.path.join(PRACTICE, "practice.jsonl")) as f:
    for line in f:
        row = json.loads(line)
        practice_by_id[row['id']] = row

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
        gold_vals = list(gold_obj['answer'].values())
        if all(gv in expl for gv in gold_vals):
            right_in_expl[fam] += 1

print("Gold exact answer string literally present in 'explanation' of wrong_answer responses:")
for fam in sorted(total_wrong_ans_by_fam.keys()):
    print(f"  {fam:10s}: {right_in_expl[fam]} / {total_wrong_ans_by_fam[fam]}")

for fam in ['affine', 'rate', 'energy', 'mean', 'product', 'variance']:
    print(f"\n=== {fam} ===")
    items = [x for x in gen1 if x['family'] == fam and x['failure'] == 'wrong_answer']
    for x in items[:2]:
        p = practice_by_id[x['id']]
        print("GOLD:", p['gold_response'][:280])
        print("PRED:", x['response'].replace('\n', ' ')[:280])
```
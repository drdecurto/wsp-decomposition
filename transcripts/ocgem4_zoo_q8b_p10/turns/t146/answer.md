```python
# Hypothesis: Look at the numbers in run 139:
# 1) Look at `affine` (34/85 = 40%) and `rate` (31/85 = 36.5%) vs `energy` (1/86), `mean` (0/85), `product` (0/85), `variance` (0/86)!
# WHY does the base model get 40% on `affine` and 36.5% on `rate`, and ZERO on `mean`, `product`, `variance`, and 1/86 on `energy`?!
# Let's check!
# In `affine` (a*x = b -> x = b/a) and `rate` (speed = distance / duration), the formula is a SINGLE division of the two numbers in the prompt!
# When b/a or distance/duration happens to be an integer (or simple fraction that the model can see in one hop without intermediate steps), the base model can sometimes output `x` or `speed_kmh` directly in `"answer"` before `"explanation"`!
# Wait: even in `affine` and `rate`, when is it right vs wrong? Let's check whether the 34 correct `affine` and 31 correct `rate` are integers vs fractions!

with open(f"{PRACTICE}/practice.jsonl") as f:
    gold_map = {o['id']: o for o in map(json.loads, f)}

for fam in ['affine', 'rate', 'energy', 'mean', 'product', 'variance']:
    sub = [r for r in gen1 if r['family'] == fam and r['expected_status'] == 'solved']
    int_ans = 0
    int_corr = 0
    frac_ans = 0
    frac_corr = 0
    for r in sub:
        g = json.loads(gold_map[r['id']]['gold_response'])['answer']
        is_int = all('/' not in str(v) for v in g.values())
        if is_int:
            int_ans += 1
            int_corr += int(r['correct'])
        else:
            frac_ans += 1
            frac_corr += int(r['correct'])
    print(f"{fam:10s}: solved={len(sub):2d} | int_gold={int_corr:2d}/{int_ans:2d} | frac_gold={frac_corr:2d}/{frac_ans:2d}")
```
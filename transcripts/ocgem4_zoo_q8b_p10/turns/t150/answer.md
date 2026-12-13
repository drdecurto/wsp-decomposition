```python
# Hypothesis: Reload gen1 and gold_map and check how often the exact rational answer (or unreduced equivalent) is already computed inside the base model's explanation!
import os, json, re
from fractions import Fraction
os.chdir(WORK)
with open("gen_1.jsonl") as f:
    gen1 = [json.loads(line) for line in f]
with open(f"{PRACTICE}/practice.jsonl") as f:
    gold_map = {o['id']: o for o in map(json.loads, f)}

for r in gen1:
    if r['family'] == 'variance' and r['language'] == 'pt' and r['view'] == 'base':
        print("variance (pt) full expl:", r['response'])
        break

# Let's check across all solved problems in gen1 how often the exact fraction or numerator/denominator appears in `explanation`!
for fam in ['affine', 'rate', 'energy', 'mean', 'product', 'variance']:
    sub = [r for r in gen1 if r['family'] == fam and r['expected_status'] == 'solved']
    in_expl = 0
    for r in sub:
        g = json.loads(gold_map[r['id']]['gold_response'])['answer']
        gv = list(g.values())[0]
        gf = Fraction(gv)
        expl = r['response'].split('"explanation"')[-1] if '"explanation"' in r['response'] else ''
        # find all numbers or fractions a / b in expl
        found = False
        for m in re.finditer(r'(\d+)\s*/\s*(\d+)', expl):
            num, den = int(m.group(1)), int(m.group(2))
            if den != 0 and Fraction(num, den) == gf:
                found = True
        for m in re.finditer(r'\b(\d+)\b', expl):
            if Fraction(int(m.group(1))) == gf:
                found = True
        if found:
            in_expl += 1
    print(f"{fam:10s}: solved={len(sub):2d}, correct={sum(r['correct'] for r in sub):2d}, exact_ans_in_expl={in_expl:2d}")
```
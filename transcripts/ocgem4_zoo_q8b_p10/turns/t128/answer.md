```python
# Hypothesis: Check English prompt and analyze the exact issues in gen1 (key ordering, decimal vs rational fraction, wrong arithmetic due to answer-first).
ex1 = gold_map[gen1[1]['id']]
print("EN PROMPT:", json.dumps(ex1['prompt'], indent=2))

# Let's analyze all 512 responses in gen1:
# 1. What order of JSON keys does the base model emit?
# 2. When status == solved, how often does the base model output a decimal/float vs fraction vs integer?
# 3. How often is the base model's answer mathematically close (float approx) to the gold rational vs completely wrong arithmetic?
from fractions import Fraction
key_orders = Counter()
decimal_approx_match = 0
exact_rational_match = 0
solved_wrong_ans = 0
for r in gen1:
    try:
        d = json.loads(r['response'])
        if isinstance(d, dict):
            key_orders[tuple(d.keys())] += 1
            if r['failure'] == 'wrong_answer':
                solved_wrong_ans += 1
                g = json.loads(gold_map[r['id']]['gold_response'])['answer']
                a = d.get('answer', {})
                if isinstance(a, dict) and set(a.keys()) == set(g.keys()):
                    all_close = True
                    all_exact = True
                    for k, gv in g.items():
                        av = str(a[k])
                        gf = float(Fraction(gv))
                        try:
                            af = float(Fraction(av))
                            if Fraction(av) != Fraction(gv):
                                all_exact = False
                        except Exception:
                            all_exact = False
                            try:
                                af = float(av)
                            except Exception:
                                all_close = False
                                continue
                        if abs(af - gf) > 1e-2 * max(1.0, abs(gf)):
                            all_close = False
                    if all_exact:
                        exact_rational_match += 1
                    elif all_close:
                        decimal_approx_match += 1
    except Exception:
        pass

print("Key orders:", key_orders.most_common(10))
print(f"Among {solved_wrong_ans} wrong_answer cases: exact_rational_match={exact_rational_match}, decimal_approx_match={decimal_approx_match}, wrong_math={solved_wrong_ans - exact_rational_match - decimal_approx_match}")
```
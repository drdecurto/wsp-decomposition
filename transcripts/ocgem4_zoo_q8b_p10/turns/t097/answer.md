```python
# Hypothesis: Quantify how many wrong_answer failures are due to: (1) key order (answer generated BEFORE explanation/facts vs gold key order), (2) decimal approximation instead of exact fraction ("592.2222222222222" instead of "5330/9"), (3) arithmetic error because answer is generated before explanation!
from fractions import Fraction

key_orders = Counter()
decimal_instead_of_frac = 0
approx_close = 0
exact_if_frac = 0
total_wa = 0

for r in gen1:
    if r["failure"] == "wrong_answer":
        total_wa += 1
        try:
            pred = json.loads(r["response"])
            keys_tuple = tuple(pred.keys())
            key_orders[keys_tuple] += 1
            gold = json.loads(gold_map[r["id"]]["gold_response"])
            g_ans = gold["answer"]
            p_ans = pred.get("answer", {})
            # Check if gold has a slash '/' in any answer value
            has_slash_gold = any("/" in str(v) for v in g_ans.values())
            has_dot_pred = any("." in str(v) for v in p_ans.values())
            if has_slash_gold and has_dot_pred:
                decimal_instead_of_frac += 1
            # Check if numerically within 1e-4
            all_close = True
            for k, gv in g_ans.items():
                if k not in p_ans:
                    all_close = False; break
                gf = float(Fraction(str(gv)))
                pf = float(Fraction(str(p_ans[k])))
                if abs(gf - pf) > 1e-3 * max(1.0, abs(gf)):
                    all_close = False; break
            if all_close and len(g_ans) > 0:
                approx_close += 1
        except Exception as e:
            pass

print(f"Total wrong_answer: {total_wa}")
print(f"Key orders in wrong_answer: {key_orders}")
print(f"Gold has fraction '/' & Pred outputs decimal '.': {decimal_instead_of_frac}/{total_wa}")
print(f"Pred is numerically close (within 0.1%) to gold (just decimal vs fraction): {approx_close}/{total_wa}")

# Also check key orders in CORRECT responses!
corr_orders = Counter()
for r in gen1:
    if r["correct"]:
        pred = json.loads(r["response"])
        corr_orders[tuple(pred.keys())] += 1
print(f"Key orders in correct: {corr_orders}")
```
```python
# Hypothesis: Let's deeply diagnose all failure modes in gen_1 (512 dev problems) to understand EXACTLY why the original model fails on ~87% of problems!
# Let's break down every single failure in gen1.
from fractions import Fraction

total = len(gen1)
correct_cnt = sum(1 for g in gen1 if g['correct'])
fail_counts = Counter(g['failure'] for g in gen1 if not g['correct'])
print(f"Total: {total}, Correct: {correct_cnt} ({correct_cnt/total:.1%}), Failures: {dict(fail_counts)}")

# Let's inspect the JSON structure, key order, and exact reason for wrong_answer, wrong_facts, wrong_status!
reasons = Counter()
for g in gen1:
    if g['correct']:
        reasons['CORRECT'] += 1
        continue
    resp = g['response'].strip()
    gold = json.loads(practice_map[g['id']]['gold_response'])
    try:
        pred = json.loads(resp)
    except Exception:
        reasons[f"JSON_ERR ({g['finish_reason']})"] += 1
        continue
    if not isinstance(pred, dict) or set(pred.keys()) != {'status', 'answer', 'facts', 'explanation'}:
        reasons['SCHEMA_ERR'] += 1
        continue
    if pred['status'] != gold['status']:
        reasons[f"STATUS_ERR: pred={pred['status']} vs gold={gold['status']} (view={g['view']}, fam={g['family']})"] += 1
        continue
    # Check facts comparison: how does the grader compare facts?
    # Notice in Example 0: pred had `"a": 455` (int) or `"efficiency": 0.8` vs `"4/5"`!
    # Wait: does the grader accept ints or decimal strings in facts, or must facts be exact rational strings?
    # Let's check when g['failure'] == 'wrong_facts' vs 'wrong_answer'!
    if g['failure'] == 'wrong_facts':
        # Find which fact key differed
        diffs = []
        if not isinstance(pred['facts'], dict) or set(pred['facts'].keys()) != set(gold['facts'].keys()):
            diffs.append("keys_mismatch")
        else:
            for fk, gv in gold['facts'].items():
                pv = pred['facts'][fk]
                if pv != gv:
                    diffs.append(f"{fk}: pred={repr(pv)} vs gold={repr(gv)}")
        reasons[f"FACTS_ERR ({g['family']}, {g['view']}): " + "; ".join(diffs[:2])] += 1
    elif g['failure'] == 'wrong_answer':
        # Compare pred['answer'] and gold['answer']
        if not isinstance(pred['answer'], dict) or set(pred['answer'].keys()) != set(gold['answer'].keys()):
            reasons[f"ANS_KEYS_ERR ({g['family']})"] += 1
        else:
            # Check if pred answer is decimal approximation of gold rational, or completely different number!
            is_dec_approx = False
            is_wrong_val = False
            for ak, gv in gold['answer'].items():
                pv = pred['answer'][ak]
                try:
                    gf = Fraction(str(gv))
                    pf = Fraction(str(pv))
                    if gf != pf:
                        if abs(float(gf) - float(pf)) <= 1e-6 * max(1.0, abs(float(gf))):
                            is_dec_approx = True
                        else:
                            is_wrong_val = True
                except Exception:
                    is_wrong_val = True
            if is_dec_approx and not is_wrong_val:
                reasons[f"ANS_DECIMAL_ROUNDING ({g['family']})"] += 1
            else:
                reasons[f"ANS_MATH_OR_FORMULA_ERR ({g['family']})"] += 1

for k, v in reasons.most_common(35):
    print(f"  {v:3d}: {k}")
```
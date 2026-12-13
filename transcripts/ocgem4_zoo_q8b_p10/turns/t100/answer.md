```python
# Hypothesis: Understand the exact failure mechanisms across ALL 512 problems in gen_1:
# 1) Why does the model output decimals instead of unreduced/reduced fractions (a/b)?
#    Notice that in affine (a*x = b), x is literally "b/a"! In rate (distance/duration), speed is literally "distance/duration"!
#    Wait: when the model outputs "60940/34", the grader compares numbers as exact rationals (`Fraction("60940/34") == Fraction("30470/17")`)!
#    Wait: let's verify if the grader accepts UNREDUCED fractions like "495/35" for "99/7"!
# 2) What about wrong_facts (64 cases) and wrong_status (30 cases)? Let's inspect them!

for r in gen1:
    if r["correct"]:
        gold = json.loads(gold_map[r["id"]]["gold_response"])
        pred = json.loads(r["response"])
        for k, gv in gold["answer"].items():
            pv = str(pred["answer"].get(k, ""))
            if "/" in gv and pv != gv:
                print(f"Unreduced/different string accepted! family={r['family']} gold={gv} pred={pv}")

print("\n--- Inspect wrong_facts (64 cases) ---")
for r in [x for x in gen1 if x["failure"] == "wrong_facts"][:8]:
    gold = json.loads(gold_map[r["id"]]["gold_response"])
    pred = json.loads(r["response"])
    print(f"view={r['view']:10s} fam={r['family']:8s} exp_st={r['expected_status']:19s} gold_facts={gold['facts']} pred_facts={pred.get('facts')}")

print("\n--- Inspect wrong_status (30 cases) ---")
for r in [x for x in gen1 if x["failure"] == "wrong_status"][:8]:
    gold = json.loads(gold_map[r["id"]]["gold_response"])
    pred = json.loads(r["response"])
    print(f"view={r['view']:10s} fam={r['family']:8s} exp_st={r['expected_status']:19s} pred_st={pred.get('status')} gold_facts={gold['facts']} pred_facts={pred.get('facts')}")
```
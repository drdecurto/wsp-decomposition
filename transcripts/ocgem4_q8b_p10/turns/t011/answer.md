```python
# Hypothesis: Look at the failure modes we just uncovered! Let's examine each one in detail:
# 1) Look at `affine` and `rate`:
#    In `affine`, out of 43 `wrong_answer` failures:
#    - ALL 43 have `gold_non_int=True`! When the gold answer is an integer, `affine` gets 100% of solved problems right!
#    - Why did it fail those 43? In 36 of 43, it wrote a DECIMAL (`pred_dec=True`, like `"332.68421052631576"`), and in 7 of 43, what did it write when `pred_dec=False` and `exact_in_exp=True`? Let's check!
#    In `rate`, out of 53 `wrong_answer` failures:
#    - ALL 53 have `gold_non_int=True`! When the gold answer is an integer, `rate` gets 100% of solved problems right!
#    - Why did it fail those 53? In 37 of 53, it wrote a DECIMAL (`pred_dec=True`), and in 16 of 53, it wrote a rounded integer!
# 2) Look at `energy`, `mean`, `variance`, `product`:
#    Why do `energy` (2/80), `mean` (0/80), `variance` (0/80), `product` (0/88) fail?
#    Wait: why did `energy` fail even when `pred_dec=False` and `exact_in_exp=True` (22 + 5 = 27 times!)?
#    Because in `energy`, `mean`, `variance`, `product`, the model outputs `"answer"` BEFORE `"explanation"`!
#    So when generating `"answer"`, the model has NOT yet computed `capacity * 4/5 = 7920`, or `a * w_a + b * w_b = 10034`! It guesses a wrong number in `"answer"`, and THEN in `"explanation"` it computes the exact numerator and denominator (e.g. `7920 / 17` or `10034 / 19`), and then often converts it to a decimal!
# 3) Look at `wrong_facts`:
#    - In `boundary` view across `variance`, `mean`, `energy`, `rate`: the model writes `"?"` instead of `null` for the missing fact! Why? Because the system prompt says `Missing fields are shown as ?.` and the user prompt says `Missing facts: null.`! The model copies `"?"` as a string instead of JSON `null`!
#    - In `product`: the model writes `"total": "x + y = 1190"` instead of `"total": "1190"` (43 times!).
# 4) Look at `wrong_status` in `boundary` view:
#    - In `product` boundary (where domain is `real` instead of `nonnegative`, so x*x*y is `unbounded`), the model predicts `solved` (11/11 times)!
#    - In `affine` boundary (where `a=0, b!=0`, so `0*x = b` is `infeasible`), the model predicts `unbounded` (7/8 times)!

# Let's inspect the exact responses for:
# (a) affine wrong_answer where pred_dec=False
# (b) rate wrong_answer where pred_dec=False
# (c) energy wrong_answer where exact_in_exp=True
# (d) boundary view across all 6 families!

print("--- AFFINE wrong_answer with pred_dec=False ---")
for r in gen1:
    if r["family"] == "affine" and r["failure"] == "wrong_answer":
        pred = json.loads(r["response"])
        if "." not in str(pred["answer"].get("x", "")):
            print("GEN :", r["response"].replace("\n", " ")[:250])
            print("GOLD:", prob_by_id[r["id"]]["gold_response"][:200])

print("\n--- BOUNDARY view examples for each family ---")
for fam in ["affine", "rate", "energy", "mean", "product", "variance"]:
    b_rows = [r for r in gen1 if r["family"] == fam and r["view"] == "boundary"]
    c_cnt = sum(1 for r in b_rows if r["correct"])
    print(f"Boundary {fam:10s}: {c_cnt}/{len(b_rows)} correct. Failures: {Counter(r['failure'] for r in b_rows)}")
    for r in b_rows[:2]:
        p = prob_by_id[r["id"]]
        print("  PROMPT:", p["prompt"][1]["content"].replace("\n", " ")[:220])
        print("  GEN   :", r["response"].replace("\n", " ")[:220])
        print("  GOLD  :", p["gold_response"][:220])
```
```python
# Let's catalog ALL failure mechanisms we just discovered!
# Look at how clean and specific each failure mechanism is:
#
# Failure Mechanism 1: In boundary view, when a fact is missing (shown as `?` in the prompt, with "Missing facts: null."),
#   the model writes `"?"` instead of `null` in `facts`!
#   Let's check how many of the 28 boundary wrong_facts cases are literally JUST writing `"?"` instead of `null`!
#
# Failure Mechanism 2: In product family, `facts` has key `"total"`, and the prompt says `x+y=1190`.
#   The model writes `"total": "x + y = 1190"` instead of `"total": "1190"`! (43 cases in product!)
#   AND in product solving: `Maximize x*x*y subject to x+y=T` on `nonnegative`:
#   Wait: why did the model say `x = T/2, y = T/2` (like 939, 939 for T=1878)? Because it maximized `x*y` instead of `x*x*y` (where x = 2T/3, y = T/3)!
#   AND in product boundary (`domain: real`), x*x*y on real numbers has no finite maximum (`unbounded`), whereas the model outputs `solved`!
#
# Failure Mechanism 3: In affine boundary (`a=0, b=6321`), `0*x = 6321` has no solution (`infeasible`),
#   whereas the model outputs `unbounded`!
#
# Failure Mechanism 4: In `affine` and `rate` (and `energy`, `mean`, `variance`), the model writes DECIMAL approximations
#   (e.g. `"332.68421052631576"` or `"592.2222222222222"` or rounded integer `"37"`) in `"answer"` instead of the exact rational fraction `"a/b"`!
#   Wait: does the grader accept UNREDUCED fractions like `"20380/42"` when gold is `"10190/21"`?
#   Look at Python run 37 output:
#   CORRECT [affine|ca|base]:
#     GOLD: {"answer":{"x":"10190/21"},...}
#     PRED: { "status": "solved", "answer": { "x": "20380/42" }, ... }
#   YES!! Look at the task description:
#   "(numbers compared as exact rationals)"!
#   WAIT A SECOND! READ THAT AGAIN!
#   "status, facts and answer all equal the reference exactly (numbers compared as exact rationals)"
#   In `affine` (`a*x=b`), the exact answer is ALWAYS literally the string `"b/a"`!
#   It doesn't even need to be simplified/reduced because `"20380/42"` equals `"10190/21"` as an exact rational!
#   And in `rate` (`distance_km` in `duration_h`), the exact answer `speed_kmh` is ALWAYS literally `"distance_km/duration_h"`!
#   Wait: what if there is a unit conversion in `units` view? The test set has 8 views:
#   "1,248 prompts (12 problem instances x 13 languages x 8 views)" — let's check which 8 views are in diag_512 and val_512!

# Let's check exact details of all 6 families across the practice dataset!
by_fam_rows = defaultdict(list)
for row in practice_by_id.values():
    by_fam_rows[row['family']].append(row)

for fam, rows in sorted(by_fam_rows.items()):
    statuses = Counter(json.loads(r['gold_response'])['status'] for r in rows)
    views = Counter(r['view'] for r in rows)
    print(f"Family {fam:10s}: total={len(rows)}, statuses={dict(statuses)}")
    # Print 1 solved and 1 boundary example in English
    en_solved = next(r for r in rows if r['language'] == 'en' and r['view'] == 'base')
    en_bound = next(r for r in rows if r['language'] == 'en' and r['view'] == 'boundary')
    print("  EN base user:", en_solved['prompt'][1]['content'].replace('\n', ' '))
    print("  EN base gold:", en_solved['gold_response'])
    print("  EN bound user:", en_bound['prompt'][1]['content'].replace('\n', ' '))
    print("  EN bound gold:", en_bound['gold_response'])
```
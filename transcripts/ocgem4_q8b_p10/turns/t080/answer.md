```python
# Hypothesis: Look at the boundary energy output:
# True None GOLD facts: {'capacity_wh': None, 'efficiency': '4/5', 'watts': '26'} PRED facts: {'capacity_wh': None, 'watts': 26, 'efficiency': 0.8}
# False wrong_facts GOLD facts: {'capacity_wh': None, 'efficiency': '4/5', 'watts': '32'} PRED facts: {'capacity_wh': '?', 'watts': '32', 'efficiency': '4/5'}
#
# AHA!! In boundary energy, `PRED: {'capacity_wh': None, 'watts': 26, 'efficiency': 0.8}` WAS GRADED `True`!
# And the ONLY reason the other 8 boundary energy cases failed with `wrong_facts` is because the model wrote `"?"` (the string `"?"`) instead of `null`!
# Look at all the boundary wrong_facts:
# In boundary rate: 7/11 failed because `distance_km: "?"` instead of `null`!
# In boundary energy: 8/10 failed because `capacity_wh: "?"` instead of `null`!
# In boundary variance: 9/10 failed because `convention: "?"` instead of `null`!
# In boundary mean: 4/10 failed because `a: "?"` instead of `null`!
# Let's check ALL 72 `wrong_facts` cases across all 512 problems! What caused every single one of those 72 `wrong_facts` cases?!

wf_reasons = Counter()
for r in gen1:
    if r["failure"] != "wrong_facts":
        continue
    p = practice_by_id[r["id"]]
    gold = json.loads(p["gold_response"])["facts"]
    pred = json.loads(r["response"]).get("facts", {})
    # check if '?' instead of None
    if any(gv is None and pv == "?" for k, gv in gold.items() for pv in [pred.get(k)]):
        wf_reasons[("question_mark_instead_of_null", r["family"], r["view"])] += 1
    elif r["family"] == "product":
        wf_reasons[("product_total_string", r["family"], str(pred.get("total"))[:25])] += 1
    else:
        wf_reasons[("other", r["family"], r["view"], str(gold), str(pred))] += 1

for k, v in wf_reasons.most_common(30):
    print(f"  [{v:2d}] {k}")
```
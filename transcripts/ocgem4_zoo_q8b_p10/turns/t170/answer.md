```python
# Hypothesis: Check what order the grader checks failures in!
# Notice: if a response has BOTH wrong_facts AND wrong_answer, which failure label does it get?
# Let's check `wrong_facts_rows` vs `wrong_answer` rows!
# In `boundary`, `answer` is `{}` (which the model got right!), so `wrong_facts` is reported when `facts` has `"?"` instead of `null`!
# Whereas in `solved` views, if `facts` is right and `answer` is wrong, it reports `wrong_answer`; if `facts` is wrong, it reports `wrong_facts` BEFORE checking `answer`!
# Let's verify how many responses in `gen1` have exact matching `status` and `facts`!

status_ok = 0
facts_ok = 0
ans_ok = 0
for r in gen1:
    g = json.loads(gold_map[r["id"]]["gold_response"])
    try:
        p = json.loads(r["response"])
        if not isinstance(p, dict): continue
    except Exception:
        continue
    if p.get("status") == g["status"]:
        status_ok += 1
        # Check if facts match (ignoring int vs str if rational)
        # Wait: in boundary rate (fr) above, PRED had `"duration_h": 22` (int) and `failure=None` (CORRECT)!
        # So the grader compares numbers in `facts` and `answer` as exact rationals (whether JSON int or string, as long as it's an exact rational)!
        # Wait: what about float in JSON? In energy (eu), `"efficiency": 0.8` matched `"4/5"` because `wrong_facts` was NOT triggered (`failure=wrong_answer`)!
print("status_ok:", status_ok, "/ 512")
```
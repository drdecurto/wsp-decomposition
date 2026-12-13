```python
# Hypothesis: Check the exact grading logic and order of checks by comparing our own grader reconstruction against `r['failure']` and `r['correct']`.
# Wait: look at `mean` and `variance` earlier where PRED had `"facts": {"a": 1667, ...}` (integers instead of strings), yet failure was `wrong_answer`, NOT `wrong_facts`!
# That means the grader accepts integers in `facts` or converts numbers to rationals, AND let's check what order the grader checks status, facts, answer!

for r in gen1:
    p = practice_by_id[r["id"]]
    gold = json.loads(p["gold_response"])
    try:
        pred = json.loads(r["response"])
    except:
        continue
    # Check if status matches
    st_ok = (pred.get("status") == gold["status"])
    if not st_ok and r["failure"] != "wrong_status":
        print("Status mismatch but failure is:", r["failure"])

# Let's check why all 73 correct responses succeeded! What families/views/answers do the 73 correct responses have?
correct_by_fam_view = Counter((r["family"], r["view"], r["expected_status"]) for r in gen1 if r["correct"])
for k, v in sorted(correct_by_fam_view.items()):
    print(f"Correct: {k} -> {v}")
```
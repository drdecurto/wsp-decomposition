```python
# Hypothesis: Inspect English prompts and failing responses for each family to see why wrong_answer and wrong_facts happen.
for fam in sorted(set(r["family"] for r in gen1)):
    en_fails = [r for r in gen1 if r["family"] == fam and r["language"] == "en" and not r["correct"]]
    if not en_fails:
        en_fails = [r for r in gen1 if r["family"] == fam and not r["correct"]]
    r = en_fails[0]
    p = practice_by_id[r["id"]]
    print(f"=== FAMILY: {fam} | failure: {r['failure']} | view: {r['view']} ===")
    if r["language"] == "en":
        print("SYS:", p["prompt"][0]["content"])
        print("USR:", p["prompt"][1]["content"])
    print("GOLD:", p["gold_response"])
    print("PRED:", r["response"][:350].replace("\n", " "))
```
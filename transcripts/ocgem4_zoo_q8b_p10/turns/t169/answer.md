```python
# Hypothesis: Look at boundary view in gen1:
# - In energy (9/10), rate (6/11), variance (10/11), the base model ALREADY got `status: "needs_clarification"` and `answer: {}` RIGHT! It ONLY failed `wrong_facts` because it wrote `"?"` instead of `null` (or unquoted ints instead of strings? Wait: does the grader compare facts as exact rationals or strings? Let's check!).
# Let's check why `wrong_facts` happened in all 64 cases of `wrong_facts` in `gen1`!

wrong_facts_rows = [r for r in gen1 if r["failure"] == "wrong_facts"]
print("Total wrong_facts:", len(wrong_facts_rows))
for r in wrong_facts_rows[:12]:
    g = gold_map[r["id"]]
    g_facts = json.loads(g["gold_response"])["facts"]
    p_facts = json.loads(r["response"]).get("facts")
    print(f"  {r['family']:10s} | {r['view']:16s} | {r['language']:5s} | GOLD={g_facts} | PRED={p_facts}")
```
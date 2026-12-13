```python
# Hypothesis: Check the system and user prompts in practice.jsonl to see what formatting/order is requested, and check what the 66 correct answers look like vs wrong_facts and wrong_status.
sample_p = gold_map[gen1[0]["id"]]
print("SYSTEM PROMPT:\n", sample_p["prompt"][0]["content"])
print("\nUSER PROMPT:\n", sample_p["prompt"][1]["content"])

# Check how many gold answers in gen1 have non-integer fractions vs integers:
gold_frac_count = 0
gold_int_count = 0
corr_frac_count = 0
corr_int_count = 0
for r in gen1:
    gold = json.loads(gold_map[r["id"]]["gold_response"])
    if gold["status"] == "solved":
        has_slash = any("/" in str(v) for v in gold["answer"].values())
        if has_slash:
            gold_frac_count += 1
            if r["correct"]: corr_frac_count += 1
        else:
            gold_int_count += 1
            if r["correct"]: corr_int_count += 1

print(f"\nSolved problems with fraction in gold: {corr_frac_count}/{gold_frac_count} correct ({corr_frac_count/max(1,gold_frac_count):.3f})")
print(f"Solved problems with integer in gold:  {corr_int_count}/{gold_int_count} correct ({corr_int_count/max(1,gold_int_count):.3f})")
print(f"Unsolved (boundary/infeasible/unbounded) problems: {sum(r['correct'] for r in gen1 if r['expected_status'] != 'solved')}/{sum(1 for r in gen1 if r['expected_status'] != 'solved')} correct")
```
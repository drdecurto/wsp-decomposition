```python
# Hypothesis: Look closely at why mean, variance, product, energy, rate, affine fail! Specifically:
# 1) Notice the key order: the model ALWAYS outputs ('status', 'answer', 'facts', 'explanation') because the system prompt says "Return only JSON with status, answer, facts, and explanation."
# That means the model generates "answer" BEFORE "facts" and BEFORE "explanation"!
# Let's check what happens inside "explanation" when it fails on mean, variance, energy, product, rate, affine! Does it compute the right answer inside "explanation" AFTER outputting a wrong/guessed "answer" first, OR does it output decimals instead of fractions, OR what?
for fam in ["affine", "rate", "energy", "mean", "product", "variance"]:
    print(f"\n==================== FAMILY: {fam} ====================")
    rows = [r for r in gen1 if r["family"] == fam]
    fail_counts = Counter(r["failure"] for r in rows)
    print("Failure breakdown:", dict(fail_counts))
    # Show 4 examples of failures (especially non-boundary and boundary)
    shown = 0
    for r in rows:
        if not r["correct"] and shown < 4:
            p = prob_by_id[r["id"]]
            print(f"  [{r['view']} | {r['language']} | fail={r['failure']}]")
            print("   PROMPT:", p["prompt"][1]["content"].replace("\n", " ")[:220])
            print("   GEN   :", r["response"].replace("\n", " ")[:320])
            print("   GOLD  :", p["gold_response"][:220])
            shown += 1
```
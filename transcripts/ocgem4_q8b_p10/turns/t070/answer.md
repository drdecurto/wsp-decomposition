```python
# Hypothesis: Check the gold answers of the 73 correct responses vs the wrong_answer responses!
# Are the 73 correct solved responses ONLY those where the gold answer happens to be an INTEGER (denominator == 1), OR did the model EVER output a fraction in `answer`?
gold_denoms_correct = Counter()
gold_denoms_wrong_ans = Counter()
pred_has_slash = Counter()

for r in gen1:
    p = practice_by_id[r["id"]]
    gold = json.loads(p["gold_response"])
    try:
        pred = json.loads(r["response"])
    except:
        pred = {}
    ans_gold = gold.get("answer", {})
    ans_pred = pred.get("answer", {})
    
    # check if any gold answer has '/'
    has_slash_gold = any("/" in str(v) for v in ans_gold.values())
    has_slash_pred = any("/" in str(v) for v in ans_pred.values()) if isinstance(ans_pred, dict) else False
    
    if r["correct"] and r["expected_status"] == "solved":
        gold_denoms_correct[(r["family"], has_slash_gold, has_slash_pred)] += 1
    elif r["failure"] == "wrong_answer":
        gold_denoms_wrong_ans[(r["family"], has_slash_gold, has_slash_pred)] += 1

print("Correct solved (family, gold_has_slash, pred_has_slash):", gold_denoms_correct)
print("Wrong answer   (family, gold_has_slash, pred_has_slash):", gold_denoms_wrong_ans)
```
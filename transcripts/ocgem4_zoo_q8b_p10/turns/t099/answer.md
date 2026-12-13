```python
# Hypothesis: Print an English system and user prompt, and check whether the correct fraction predictions output fractions ("99/7") or terminating decimals ("449.5"), and check how wrong_facts and wrong_status fail.
en_p = [gold_map[r["id"]] for r in gen1 if r["language"] == "en"][0]
print("EN SYSTEM:\n", en_p["prompt"][0]["content"])
print("EN USER:\n", en_p["prompt"][1]["content"])

# Check how the 38 correct fraction answers were formatted by the original model!
slash_in_pred_corr = 0
slash_in_pred_all = 0
for r in gen1:
    try:
        pred = json.loads(r["response"])
        has_slash = any("/" in str(v) for v in pred.get("answer", {}).values())
        if has_slash:
            slash_in_pred_all += 1
            if r["correct"]: slash_in_pred_corr += 1
    except:
        pass
print(f"\nPred uses '/' in answer: {slash_in_pred_all} total, {slash_in_pred_corr} correct")

# Check why the 38 fraction answers were correct if they didn't use '/'!
for r in gen1:
    gold = json.loads(gold_map[r["id"]]["gold_response"])
    if gold["status"] == "solved" and any("/" in str(v) for v in gold["answer"].values()) and r["correct"]:
        pred = json.loads(r["response"])
        print("Correct frac gold vs pred:", gold["answer"], "vs", pred["answer"])
        break
```
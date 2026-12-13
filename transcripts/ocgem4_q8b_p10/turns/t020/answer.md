```python
# Hypothesis: Look at those token IDs in Run 18!
# 1) `: null` is `[25, 845]` (`:` followed by SINGLE TOKEN `845` = `' null'`)!
#    And `: "?"` is `[25, 82729]` (`:` followed by SINGLE TOKEN `82729` = `' "?"'`)!
#    WAIT A SECOND!
#    `' "?"'` is literally a SINGLE token in the Qwen3 vocabulary: token ID `82729` (`' "?"'`)!
#    And `' null'` is a SINGLE token in the Qwen3 vocabulary: token ID `845` (`' null'`)!
#    Let's verify what tokens appear in `gen_1.jsonl` when the model fails on `boundary` facts!
for r in gen1:
    if r["view"] == "boundary" and r["failure"] == "wrong_facts":
        ids = tok.encode(r["response"]).ids
        toks = [tok.id_to_token(i) for i in ids]
        print(f"{r['family']:10s} {r['language']:5s}: has 82729 (' \"?\"')={82729 in ids}, has 845 (' null')={845 in ids} | {r['response'].replace(chr(10), ' ')[:160]}")
```
```python
# Hypothesis: Look at the 6 families in practice (`rate`, `energy`, `affine`, `mean`, `variance`, `product`) and compare them to those tokens (`usable`, `convention`, `mean`, `optimum`, ` ->`, ` =`, `missing`)!
# Wait:
# - In `energy`: usable energy = capacity_wh * efficiency -> `usable`!
# - In `variance`: convention = population / sample, mean = (a+b+c)/3 -> `convention`, `mean`!
# - In `product`: optimum of x*x*y -> `optimum`!
# - In `boundary`: missing fact -> `missing`!
# - And ` ->` and ` =`: in the worked JSON responses (derivation-first), the `explanation` string uses `=` and `->` to write out the derivation steps!
# AND WAIT A SECOND!
# Why did we look at the families in `practice.jsonl` vs the prompt description ("journey / average speed, integer production planning, compound interest")?
# Let's check `stats.json` in `$WSP_ROOT/wsp/practice/stats.json`!
with open(f"{PRACTICE}/stats.json") as f:
    stats = json.load(f)
print(json.dumps(stats, indent=2))
```
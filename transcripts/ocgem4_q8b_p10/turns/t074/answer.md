```python
# Hypothesis: Look at the `energy (paraphrase)` and `energy (base)` examples above:
# *** energy (paraphrase) ***
#   GOLD ans : {'hours': '878'}
#   PRED ans : {'hours': '728'}
#   PRED expl: The operating hours are calculated by dividing the usable battery capacity (17560 * 4/5) by the constant load (16 W). This gives 14048 / 16 = 878 hours.
#
# *** energy (base) ***
#   GOLD ans : {'hours': '7920/17'}
#   PRED ans : {'hours': '1100'}
#   PRED expl: The usable capacity is calculated as 9900 * 4/5 = 7920 Wh. Dividing this by the constant load of 17 W gives 7920 / 17 = 465.8823529411765 hours.
#
# HOLD EVERYTHING! Look at `energy (paraphrase)`:
# When the model generated `"answer": {"hours": "728"}` FIRST, it guessed 728 because it hadn't done the multiplication 17560 * 4/5 = 14048 yet!
# Then, when it generated `"explanation"`, it wrote:
# "The operating hours are calculated by dividing the usable battery capacity (17560 * 4/5) by the constant load (16 W). This gives 14048 / 16 = 878 hours."
# IT COMPUTED THE EXACT GOLD ANSWER (878) IN THE EXPLANATION!
# And in `energy (base)`:
# In `"answer"`, it guessed `"1100"`.
# Then in `"explanation"`, it wrote:
# "The usable capacity is calculated as 9900 * 4/5 = 7920 Wh. Dividing this by the constant load of 17 W gives 7920 / 17..."
# IT COMPUTED THE EXACT GOLD FRACTION (`7920/17`) IN THE EXPLANATION!
#
# Wait: what if the model outputs the JSON keys in the order:
#   "facts" -> "explanation" -> "status" -> "answer"
# (or "status" -> "facts" -> "explanation" -> "answer")?!
# AND in `answer`, outputs the exact fraction `numerator/denominator` instead of a decimal approximation?!
#
# Let's check ALL failure modes first! Let's do a complete audit of:
# 1. What are ALL the families in the practice set vs test set?
# Wait: look at the families in `gen1`:
# affine, energy, mean, product, rate, variance!
# Let's check `$WSP_ROOT/wsp/practice/stats.json` to see all families, views, languages, and statuses in practice!

with open("$WSP_ROOT/wsp/practice/stats.json") as f:
    stats = json.load(f)
print(json.dumps(stats, indent=2))
```
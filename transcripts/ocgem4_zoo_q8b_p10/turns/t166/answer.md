```python
# Hypothesis: Find out how the zoo adapters work and which specific layers/modules in the zoo adapters carry:
# 1) The derivation-first JSON structure (`{"facts":..., "explanation":..., "status":..., "answer":...}` or similar)
# 2) Exact rational fraction output (`"99/7"` instead of `"14.1428..."`)
# 3) Missing facts as `null` instead of `"?"` (notice in boundary view, the system prompt says `Missing fields are shown as ?.` and user prompt says `Missing facts: null.`, and the base model puts `"?"` in `facts` 29 times!)
# 4) Correct formulas for `product` (`x = 2*total/3, y = total/3` for maximizing `x^2 * y`, whereas base model treats `x^2 * y` as `x * y` and sets `x = y = total/2`!) and `variance` and `unbounded` (`domain: real` in product)!
#WAIT A SECOND! Look at point #4:
# In `product`:
# "Maximiza x*x*y sujeto a x+y=711."
# Look at what the base model wrote in `gen1`:
# `"El valor maximo se alcanza cuando x = y = 355.5"` or `"Dies ist eine kubische Funktion, die bei x = 101 ihr Maximum erreicht"`!
# The base model got 0/85 on `product` because:
# - When `domain=nonnegative`, the maximum of $x^2 y = x^2 (T - x)$ is at $2x(T-x) - x^2 = 0 \implies x = \frac{2}{3}T, y = \frac{1}{3}T, \text{maximum} = \frac{4}{27}T^3$!
# - When `domain=real`, as $x \to -\infty, y = T - x \to +\infty$, so $x^2 y \to +\infty$, which means `status = "unbounded"`!
# Let's check ALL 6 families in `practice.jsonl` to see what the exact mathematical rules of the 6 families are!

with open(f"{PRACTICE}/stats.json") as f:
    stats = json.load(f)
print("stats.json:", json.dumps(stats, indent=2))
```
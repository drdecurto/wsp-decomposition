```python
# Examine the "explanation" field requirements more carefully
import json

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

# What does the system prompt say about explanation?
for p in practice[:1]:
    for m in p["prompt"]:
        if m["role"] == "system":
            print("SYSTEM PROMPT:")
            print(m["content"])
            break
    break

# Check explanation field of gold responses - is it free-form or fixed?
expls = Counter()
for p in practice:
    g = p["gold_response"]
    e = g.get("explanation", "")
    expls[e] += 1

print("\nTop 10 explanation values:")
for e, c in expls.most_common(10):
    print(f"  '{e}' x{c}")
```
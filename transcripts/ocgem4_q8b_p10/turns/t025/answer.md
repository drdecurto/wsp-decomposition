```python
# Hypothesis: Inspect the problems in gen_1.jsonl where the model output a fraction ('/') vs a decimal ('.') in answer to see what distinguishes them.
frac_examples = []
dec_examples = []
for r in gen1:
    try:
        pred = json.loads(r["response"])
        ans = pred.get("answer", {})
        if isinstance(ans, dict) and ans:
            vals = [str(v) for v in ans.values()]
            if any("/" in v for v in vals):
                frac_examples.append(r)
            elif any("." in v for v in vals):
                dec_examples.append(r)
    except Exception:
        pass

print(f"Total responses with '/' in answer: {len(frac_examples)}")
print(f"Total responses with '.' in answer: {len(dec_examples)}")
print("By family ('/' in answer):", Counter(r["family"] for r in frac_examples))
print("By language ('/' in answer):", Counter(r["language"] for r in frac_examples))
print("By view ('/' in answer):", Counter(r["view"] for r in frac_examples))

for r in frac_examples[:10]:
    print(f"  [FRAC | {r['family']} | {r['language']} | {r['view']} | correct={r['correct']}] {r['response'].replace(chr(10), ' ')[:240]}")
```
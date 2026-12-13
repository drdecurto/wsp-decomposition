```python
# Hypothesis: Breakdown gen_1 failures by 'failure' field, 'view', 'family', and 'language', and examine what actually fails inside wrong_answer / invalid_json / wrong_status / wrong_facts.
print("Failure counts:", Counter(r["failure"] for r in gen1))
for v in sorted(by_view):
    c = Counter(r["failure"] for r in gen1 if r["view"] == v)
    print(f"View {v:18s}: {dict(c)}")
for fam in sorted(set(r["family"] for r in gen1)):
    c = Counter(r["failure"] for r in gen1 if r["family"] == fam)
    print(f"Family {fam:16s}: {dict(c)}")
```
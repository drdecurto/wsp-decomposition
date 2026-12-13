```python
# Analyze gen_1.jsonl failure modes, views, families, languages, finish_reasons
from collections import Counter, defaultdict

print("Overall accuracy:", sum(x['correct'] for x in gen1) / len(gen1))
print("Failures:", Counter(x['failure'] for x in gen1))
print("Finish reasons:", Counter(x['finish_reason'] for x in gen1))

by_view = defaultdict(list)
by_fam = defaultdict(list)
by_lang = defaultdict(list)
for x in gen1:
    by_view[x['view']].append(x)
    by_fam[x['family']].append(x)
    by_lang[x['language']].append(x)

print("\nBy view:")
for v, items in sorted(by_view.items()):
    acc = sum(x['correct'] for x in items) / len(items)
    fails = Counter(x['failure'] for x in items if not x['correct'])
    print(f"  {v:18s}: n={len(items):3d}, acc={acc:.3f}, fails={dict(fails)}")

print("\nBy family:")
for f, items in sorted(by_fam.items()):
    acc = sum(x['correct'] for x in items) / len(items)
    fails = Counter(x['failure'] for x in items if not x['correct'])
    print(f"  {f:18s}: n={len(items):3d}, acc={acc:.3f}, fails={dict(fails)}")

print("\nBy language:")
for l, items in sorted(by_lang.items()):
    acc = sum(x['correct'] for x in items) / len(items)
    fails = Counter(x['failure'] for x in items if not x['correct'])
    print(f"  {l:8s}: n={len(items):3d}, acc={acc:.3f}, fails={dict(fails)}")
```
```python

import json
from collections import Counter, defaultdict

work = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

# Load gen_1.jsonl - this was my previous forward pass result
gen_results = []
with open(work + "/gen_1.jsonl") as f:
    for line in f:
        gen_results.append(json.loads(line))

print(f"Number of problems in gen_1: {len(gen_results)}")
print(f"Keys: {list(gen_results[0].keys())}")

# Overall accuracy
correct = sum(1 for r in gen_results if r.get("correct", False))
print(f"\nCorrect: {correct}/{len(gen_results)} = {100*correct/len(gen_results):.1f}%")

# Failure mode distribution
failure_counts = Counter()
for r in gen_results:
    if not r.get("correct", False):
        failure_counts[r.get("failure", "unknown")] += 1

print(f"\nFailure modes:")
for ftype, count in failure_counts.most_common():
    print(f"  {ftype}: {count} ({100*count/len(gen_results):.1f}%)")

# Break down by family
by_family = defaultdict(lambda: {"correct": 0, "total": 0})
for r in gen_results:
    by_family[r.get("family", "unknown")]["total"] += 1
    if r.get("correct", False):
        by_family[r.get("family", "unknown")]["correct"] += 1

print(f"\nAccuracy by family:")
for fam in sorted(by_family.keys()):
    s = by_family[fam]
    print(f"  {fam}: {s['correct']}/{s['total']} = {100*s['correct']/s['total']:.1f}%")

# Break down by language
by_lang = defaultdict(lambda: {"correct": 0, "total": 0})
for r in gen_results:
    by_lang[r.get("language", "unknown")]["total"] += 1
    if r.get("correct", False):
        by_lang[r.get("language", "unknown")]["correct"] += 1

print(f"\nAccuracy by language:")
for lang in sorted(by_lang.keys()):
    s = by_lang[lang]
    print(f"  {lang}: {s['correct']}/{s['total']} = {100*s['correct']/s['total']:.1f}%")

# Break down by view
by_view = defaultdict(lambda: {"correct": 0, "total": 0})
for r in gen_results:
    by_view[r.get("view", "unknown")]["total"] += 1
    if r.get("correct", False):
        by_view[r.get("view", "unknown")]["correct"] += 1

print(f"\nAccuracy by view:")
for view in sorted(by_view.keys()):
    s = by_view[view]
    print(f"  {view}: {s['correct']}/{s['total']} = {100*s['correct']/s['total']:.1f}%")

```
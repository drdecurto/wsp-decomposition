```python
import json
from collections import Counter, defaultdict

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

data = []
with open(W + "/gen_1.jsonl") as f:
    for line in f:
        line = line.strip()
        if line:
            data.append(json.loads(line))

n = len(data)
correct = sum(d["correct"] for d in data)
print(f"n={n} correct={correct} acc={correct/n:.3f}")

# Failure breakdown
fc = Counter()
for d in data:
    if not d["correct"]:
        fc[d["failure"]] += 1
print("\nFailure counts (incorrect rows):")
for k, v in fc.most_common():
    print(f"  {k}: {v}")

# Accuracy by view
by_view = defaultdict(lambda: [0, 0])
for d in data:
    by_view[d["view"]][0] += int(d["correct"])
    by_view[d["view"]][1] += 1
print("\nAccuracy by view:")
for k, (c, t) in sorted(by_view.items(), key=lambda x: -x[1][1]):
    print(f"  {k}: {c}/{t} = {c/t:.3f}")

# Accuracy by language
by_lang = defaultdict(lambda: [0, 0])
for d in data:
    by_lang[d["language"]][0] += int(d["correct"])
    by_lang[d["language"]][1] += 1
print("\nAccuracy by language:")
for k, (c, t) in sorted(by_lang.items(), key=lambda x: -x[1][1]):
    print(f"  {k}: {c}/{t} = {c/t:.3f}")

# Accuracy by expected_status
by_st = defaultdict(lambda: [0, 0])
for d in data:
    by_st[d["expected_status"]][0] += int(d["correct"])
    by_st[d["expected_status"]][1] += 1
print("\nAccuracy by expected_status:")
for k, (c, t) in sorted(by_st.items()):
    print(f"  {k}: {c}/{t} = {c/t:.3f}")

# finish_reason and completion_tokens stats
fr = Counter(d["finish_reason"] for d in data)
print("\nfinish_reason:", dict(fr))
cts = [d["completion_tokens"] for d in data]
print(f"completion_tokens: mean={sum(cts)/len(cts):.0f}, max={max(cts)}")
```
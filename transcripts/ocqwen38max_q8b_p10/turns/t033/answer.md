```python
# Hypothesis: aggregate gen_1 failures by failure type, family, view, language, and token limit to identify largest repair target.
import json, pathlib, collections, statistics

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
rows=[]
with (WORK/"gen_1.jsonl").open() as f:
    for line in f:
        rows.append(json.loads(line))

print("n", len(rows))
print("correct mean", sum(r["correct"] for r in rows)/len(rows))

fail=collections.Counter(r["failure"] for r in rows)
print("\nfailure:", dict(fail))

fin=collections.Counter(r["finish_reason"] for r in rows)
print("finish_reason:", dict(fin))

lens=[r["completion_tokens"] for r in rows]
print("len mean/median/max", sum(lens)/len(lens), sorted(lens)[len(lens)//2], max(lens))
print(">=511", sum(1 for l in lens if l>=511))

for dim in ["family","view","language"]:
    agg=collections.defaultdict(lambda: [0,0])
    for r in rows:
        agg[r[dim]][0]+= r["correct"]
        agg[r[dim]][1]+=1
    print("\nby", dim)
    for k,v in sorted(agg.items(), key=lambda kv: kv[1][0]/max(1,kv[1][1])):
        print(f"  {k:20s} {v[0]:3d}/{v[1]:3d}  {v[0]/v[1]:.3f}")

# failure by family/view combos top
combo=collections.Counter((r["family"], r["failure"]) for r in rows if not r["correct"])
print("\ntop family/failure")
for k,v in combo.most_common(20):
    print(" ", k, v)

combo2=collections.Counter((r["view"], r["failure"]) for r in rows if not r["correct"])
print("\ntop view/failure")
for k,v in combo2.most_common(20):
    print(" ", k, v)

# examples of common failures
seen=collections.Counter()
for r in rows:
    if not r["correct"] and seen[r["failure"]] < 2:
        seen[r["failure"]]+=1
        print("\nFAIL", r["failure"], r["family"], r["language"], r["view"], "tokens", r["completion_tokens"])
        print("resp:", r["response"][:350].replace("\n","\\n"))
```
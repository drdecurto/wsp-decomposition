```python
# Hypothesis: reconstruct prior sweep results from gen_3/gen_4 files; compute accuracies/failures by strength to decide next action.
import json, collections, os, math
work="runs/ocqwen38max_zoo_q8b_p10/work"

def summarize(path):
    rows=[json.loads(l) for l in open(path)]
    n=len(rows)
    acc=sum(r.get("correct",False) for r in rows)/max(n,1)
    fails=collections.Counter(r.get("failure") for r in rows if not r.get("correct"))
    return n, acc, fails

def summarize_by(rows, key):
    d=collections.defaultdict(lambda:[0,0])
    for r in rows:
        k=r.get(key)
        d[k][1]+=1
        if r.get("correct"): d[k][0]+=1
    return {k:(c,t,c/t) for k,(c,t) in d.items()}

print("Forward pass files summary")
for base, tags in [("gen_2", ["original","s1","s2","s4"]),
                   ("gen_3", ["original","s1","s2","s3"]),
                   ("gen_4", ["original","s2.25","s2.5","s2.75"])]:
    print("\n", base)
    for tag in tags:
        p=f"{work}/{base}_{tag}.jsonl"
        if not os.path.exists(p):
            print("  missing", p); continue
        n,acc,fails=summarize(p)
        # mean length, cut
        rows=[json.loads(l) for l in open(p)]
        import statistics
        mean_len=statistics.mean(len(r.get("response","").split()) for r in rows) if rows else 0
        cut=sum(1 for r in rows if r.get("failure")=="cut_at_max_tokens")
        print(f"  {tag:10s} n={n} acc={acc:.4f} mean_words={mean_len:.1f} cut={cut} fails={dict(fails)}")

# Also check if gen_1 was original baseline
p=f"{work}/gen_1.jsonl"
if os.path.exists(p):
    rows=[json.loads(l) for l in open(p)]
    n=len(rows); acc=sum(r.get("correct") for r in rows)/n
    fails=collections.Counter(r.get("failure") for r in rows if not r.get("correct"))
    print("\ngen_1 n", n, "acc", round(acc,4), dict(fails))
```
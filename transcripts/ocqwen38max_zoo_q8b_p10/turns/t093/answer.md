```python
# Hypothesis: gen_5 sweep contains the most recent edit's dose-response on the 104 confirm ids; summarize accuracy/failures/flips to choose whether to keep this edit.
import json, os, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"

def load_jsonl(p):
    rows=[]
    with open(p) as f:
        for line in f:
            line=line.strip()
            if line:
                rows.append(json.loads(line))
    return rows

def summarize(rows):
    n=len(rows)
    acc=sum(r["correct"] for r in rows)/n if n else 0
    fails=collections.Counter(r.get("failure") for r in rows if not r["correct"])
    return n, acc, fails

gen5_files = sorted([f for f in os.listdir(work) if f.startswith("gen_5")])
summary = {}
for f in gen5_files:
    rows=load_jsonl(os.path.join(work,f))
    n, acc, fails = summarize(rows)
    summary[f]=(rows,n,acc,fails)
    print(f, "n", n, "acc", round(acc,4), dict(fails))

# paired flips vs original
orig_rows = summary["gen_5_original.jsonl"][0]
orig_by_id = {r["id"]: r for r in orig_rows}
for f,(rows,n,acc,fails) in summary.items():
    if f == "gen_5_original.jsonl": continue
    ed_by_id={r["id"]:r for r in rows}
    wr=sum(1 for i,r in orig_by_id.items() if not r["correct"] and ed_by_id[i]["correct"])
    rw=sum(1 for i,r in orig_by_id.items() if r["correct"] and not ed_by_id[i]["correct"])
    print(f, "acc", round(acc,4), "wrong->right", wr, "right->wrong", rw, "net", wr-rw)

# by view/language for strongest candidate maybe
def by_key(rows, key):
    d=collections.defaultdict(lambda:[0,0])
    for r in rows:
        d[r[key]][0]+=r["correct"]
        d[r[key]][1]+=1
    return {k:(v[0]/v[1], v[1]) for k,v in sorted(d.items())}

for f in ["gen_5_original.jsonl"] + [x for x in summary if x != "gen_5_original.jsonl"]:
    rows=summary[f][0]
    print("\n", f, "by view")
    print({k: round(v[0],3) for k,v in by_key(rows, "view").items()})
```
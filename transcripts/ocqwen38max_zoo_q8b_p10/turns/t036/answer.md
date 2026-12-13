```python
import json, collections

def summarize(fn):
    rows = [json.loads(l) for l in open(fn)]
    n = len(rows)
    corr = sum(r.get("correct", False) for r in rows)
    fails = collections.Counter(r.get("failure") for r in rows if not r.get("correct"))
    by_view = collections.defaultdict(lambda: [0,0])
    by_lang = collections.defaultdict(lambda: [0,0])
    by_fam = collections.defaultdict(lambda: [0,0])
    cut = 0
    for r in rows:
        by_view[r.get("view")][1] += 1
        by_lang[r.get("language")][1] += 1
        by_fam[r.get("family")][1] += 1
        if r.get("correct"):
            by_view[r.get("view")][0] += 1
            by_lang[r.get("language")][0] += 1
            by_fam[r.get("family")][0] += 1
        if r.get("finish_reason") == "length":
            cut += 1
    print(f"== {fn}: n={n} acc={corr/n:.3f} cut={cut}")
    print(" failures:", dict(fails))
    print(" view:", {k: f"{v[0]}/{v[1]}" for k, v in sorted(by_view.items())})
    print(" lang:", {k: f"{v[0]}/{v[1]}" for k, v in sorted(by_lang.items())})
    print(" fam:", {k: f"{v[0]}/{v[1]}" for k, v in sorted(by_fam.items())})
    return rows

rows1 = summarize("gen_1.jsonl")
rows2o = summarize("gen_2_original.jsonl")
rows2_s1 = summarize("gen_2_s1.jsonl")
rows2_s2 = summarize("gen_2_s2.jsonl")
rows2_s4 = summarize("gen_2_s4.jsonl")
```
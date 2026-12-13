```python
# Hypothesis: saved gen_5 outputs let us diagnose failures and what the s3 edit changed, without spending a forward pass.
import json, os, collections
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
def load_jsonl(p):
    return [json.loads(l) for l in open(p) if l.strip()]
orig=load_jsonl(work+"/gen_5_original.jsonl")
s3=load_jsonl(work+"/gen_5_s3.jsonl")
s1=load_jsonl(work+"/gen_5_s1.jsonl")

print("orig n", len(orig))
# failures by view x failure
tab=collections.defaultdict(collections.Counter)
for r in orig:
    tab[r["view"]][r.get("failure") if not r["correct"] else "OK"]+=1
for v in sorted(tab):
    print(f"{v:20s}", dict(tab[v]))

# failures by family and language
fam=collections.defaultdict(lambda:[0,0]); lang=collections.defaultdict(lambda:[0,0])
for r in orig:
    fam[r["family"]][0]+=r["correct"]; fam[r["family"]][1]+=1
    lang[r["language"]][0]+=r["correct"]; lang[r["language"]][1]+=1
print("\nfamily:", {k:(v[0],v[1]) for k,v in fam.items()})
print("\nlang:", {k:(v[0],v[1]) for k,v in sorted(lang.items())})
```
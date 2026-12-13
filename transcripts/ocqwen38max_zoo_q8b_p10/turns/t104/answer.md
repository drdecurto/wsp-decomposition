```python
# Hypothesis: s3 (stronger) may have changed output format (fractions) or arithmetic for mean/product/variance families; inspect its mean responses and invalid_json causes.
import json, collections
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
def load_jsonl(p): return [json.loads(l) for l in open(p) if l.strip()]
prac={}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        r=json.loads(line); prac[r["id"]]=r

s3={r["id"]:r for r in load_jsonl(work+"/gen_5_s3.jsonl")}
orig={r["id"]:r for r in load_jsonl(work+"/gen_5_original.jsonl")}

# mean family examples
for i,r in s3.items():
    if prac[i]["family"]=="mean" and i in orig:
        print("="*70)
        print("lang", r["language"], "view", r["view"], "orig_fail", orig[i].get("failure"), "s3_fail", r.get("failure"))
        print("GOLD:", prac[i]["gold_response"][:200])
        print("ORIG:", orig[i]["response"][:200].replace("\n"," "))
        print("S3  :", r["response"][:200].replace("\n"," "))
        break

# count rational-format answers in original vs s3 (look for "/" in answer field)
def frac_share(rows):
    n=0; f=0
    for r in rows.values():
        try:
            j=json.loads(r["response"])
            ans=j.get("answer",{})
            if isinstance(ans,dict):
                for v in ans.values():
                    n+=1
                    if isinstance(v,str) and "/" in v: f+=1
        except Exception: pass
    return f,n
print("\norig fraction answers:", frac_share(orig), "s3 fraction answers:", frac_share(s3))

# invalid json examples in s3
bad=[r for r in s3.values() if r.get("failure")=="invalid_json"]
print("\ns3 invalid_json count", len(bad))
for r in bad[:2]:
    print("---", r["language"], r["view"], prac[r["id"]]["family"])
    print(r["response"][:300].replace("\n"," "))
```
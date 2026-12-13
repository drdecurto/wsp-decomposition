```python
# Hypothesis: current failures are due to exact output-contract/fact/answer formatting; join practice gold to gen rows and inspect full invalid examples.
import os, json, collections
os.chdir("$WSP_ROOT/wsp")
work="runs/ocqwen38max_zoo_q8b_p10/work"

# Check current edit scale for one tensor by comparing current delta norm to recomputed average delta norm.
name="model.layers.35.mlp.gate_proj.weight"
orig = load_original(name)
cur = load(name)
cur_delta_norm = float((cur-orig).norm())
print("current delta norm", name, cur_delta_norm, "rel", cur_delta_norm/float(orig.norm()))

# recompute average delta across full adapters for this tensor only
full_adapters = [a for a in ADAPTERS if a not in ("v2_no_counterfactual", "v2_translated")]
avg = None; cnt=0
for a in full_adapters:
    try:
        d = adapter_delta(a, name)
        if avg is None: avg = d.clone()
        else: avg += d
        cnt += 1
        del d
    except Exception as e:
        print("fail", a, e)
avg /= cnt
avg_norm = float(avg.norm())
print("avg delta norm", avg_norm, "ratio current/avg", cur_delta_norm/avg_norm)
del avg, orig, cur

# Load selected generated rows
gen1 = {json.loads(l)["id"]: json.loads(l) for l in open(f"{work}/gen_1.jsonl")}
s25 = {json.loads(l)["id"]: json.loads(l) for l in open(f"{work}/gen_4_s2.5.jsonl")}

# ids of interest: wrong_facts and wrong_answer examples, invalid examples
ids_needed = ["e32a4fd6ee3aa37e1085ad43", "f5e298e172d184bb4f75dede",
              "8dd30be24d81b736e0bb40ff", "d186b3e0735af3879295b416",
              "16590b1eaf15e6e3b525b50b", "f6150502937f11eb7715cdec", "69778ce5042790313c8e4638"]
ids_needed = set(ids_needed)
# also add some current invalid from s25
ids_needed.update([i for i,r in s25.items() if r.get("failure")=="invalid_json"][:5])

prac = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        obj = json.loads(line)
        if obj["id"] in ids_needed:
            prac[obj["id"]] = obj
            if len(prac)==len(ids_needed): break
print("found practice", len(prac))

for i in list(ids_needed)[:6]:
    if i not in prac: continue
    g=prac[i]["gold_response"]
    print("\n=== ID", i, prac[i]["language"], prac[i]["view"], prac[i]["family"])
    print("GOLD:", g[:400].replace("\n","\\n"))
    if i in gen1:
        print("GEN1 fail:", gen1[i].get("failure"))
        print("GEN1:", gen1[i]["response"][:400].replace("\n","\\n"))
    if i in s25:
        print("S25 fail:", s25[i].get("failure"))
        print("S25:", s25[i]["response"][:400].replace("\n","\\n"))
```
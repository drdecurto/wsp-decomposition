```python
import json, collections
p_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
rows = {json.loads(l)["id"]: json.loads(l) for l in open(p_path)}
recs = [json.loads(l) for l in open("$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/gen_1.jsonl")]

def norm_facts(f):
    if f is None: return None
    out = {}
    for k,v in f.items():
        if v is None: out[k]=None
        else: out[k]=str(v)
    return out

cat = collections.Counter()
examples = collections.defaultdict(list)
for r in recs:
    gold = json.loads(rows[r["id"]]["gold_response"])
    try: resp = json.loads(r["response"])
    except: continue
    if set(resp.keys())!={"status","answer","facts","explanation"}: continue
    if resp.get("status")!=gold["status"]: continue
    gf, rf = gold.get("facts"), resp.get("facts")
    if gf == rf:
        cat["facts_exact"] += 1
        continue
    if norm_facts(gf)==norm_facts(rf):
        cat["facts_type_only"] += 1
        if len(examples["facts_type_only"])<4: examples["facts_type_only"].append((gf, rf))
        continue
    if rf is None: cat["facts_null"]+=1
    elif set(gf.keys())!=set(rf.keys()):
        cat["facts_keys_differ"]+=1
        if len(examples["facts_keys_differ"])<3: examples["facts_keys_differ"].append((r["view"], gf, rf))
    else:
        diff = {k:(gf[k], rf[k]) for k in gf if norm_facts({k:gf[k]})[k]!=norm_facts({k:rf[k]})[k]}
        cat["facts_values_differ"]+=1
        if len(examples["facts_values_differ"])<4: examples["facts_values_differ"].append((r["view"], diff))

print(cat)
for k, exs in examples.items():
    print("\n---", k)
    for e in exs[:3]:
        print(str(e)[:300])
```
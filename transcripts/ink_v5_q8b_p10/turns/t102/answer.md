```python
import os, json
# check paired files for pass 3
for suffix in ["original","edited"]:
    f = f"gen_3_{suffix}.jsonl"
    if os.path.exists(f):
        with open(f) as fh:
            first = fh.readline()
            print(f, "first line len", len(first))
            d = json.loads(first)
            print("keys", list(d.keys())[:10])
            # extract comparison/accuracy if present
            for k,v in d.items():
                if isinstance(v, dict) and any(x in str(v) for x in ["accuracy","comparison","original","edited"]):
                    print("key", k, "snippet", str(v)[:300])
            break
else:
    print("no gen_3 pair")
# also check other gen files
gens = [f for f in os.listdir(".") if f.startswith("gen_") and f.endswith(".jsonl")]
print("gen files:", gens[-6:])
```


The examples reveal the real failure: the model emits **decimal‑float strings** (`"592.2222222222222"`) instead of **exact rational strings** (`"5330/9"`), and sometimes integers (`56`) instead of strings. Let me pull the exact `gold_response` to confirm the required format for each.

```python
import os, json, pickle
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
gold = pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
def gr(i): 
    g=gold[i]
    return g.get('gold_response') or g.get('response') or {k:v for k,v in g.items() if 'resp' in k.lower()}
for i in ["2c7e8e326922da2b91095276","79b7739914c57994b1df3e5f","395ec98f7ef475ec6e01a58e","bd2423188410d228bc0a0".replace("bc0a0","bc0a0")]:
    pass
for i in ["2c7e8e326922da2b91095276","79b7739914c57994b1df3e5f","395ec98f7ef475ec6e01a58e","bd2423188410d228bc0a0"]:
    if i in gold:
        g=gold[i]
        print("====", i, "====")
        print("keys:", list(g.keys()))
        print("gold_response:", json.dumps(g.get("gold_response"))[:400])
```
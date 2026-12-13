```python
# Hypothesis: consensus_factors.pkl contains reusable low-rank components; inspect keys/shapes without printing large arrays.
import pickle, os, sys
WORKTOP="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
NESTED=WORKTOP+"/runs/ocqwen38max_zoo_q8b_p10/work"
p=f"{NESTED}/consensus_factors.pkl"
print("size MB", os.path.getsize(p)/1e6)
with open(p,"rb") as f:
    cf=pickle.load(f)
print(type(cf))
if isinstance(cf, dict):
    keys=list(cf.keys())
    print("n keys", len(keys))
    print(keys[:10])
    k=keys[0]
    v=cf[k]
    print("key", k, "value type", type(v))
    if isinstance(v, dict):
        print(" subkeys", list(v.keys())[:20])
        for kk,vv in list(v.items())[:5]:
            print("  ", kk, type(vv), getattr(vv,"shape",None), getattr(vv,"dtype",None))
    elif isinstance(v, (list,tuple)):
        print(" len", len(v))
        for vv in v[:3]:
            print("  item", type(vv), getattr(vv,"shape",None), getattr(vv,"dtype",None))
    else:
        print(" value", getattr(v,"shape",None), getattr(v,"dtype",None))
elif isinstance(cf, (list,tuple)):
    print("len", len(cf))
    v=cf[0]
    print(type(v), getattr(v,"shape",None))
```
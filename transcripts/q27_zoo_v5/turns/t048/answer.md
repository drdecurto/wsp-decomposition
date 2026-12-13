

The `%` in a tensor name broke the format string. Let me print without `%` formatting on names.

```python
import os, json, collections
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
c=json.load(open(WORK+"/consensus_all.json"))
print("families in consensus:", list(c.keys()))
# entry layout: [name, n, c, d, z]? infer from one
sample=c['v2_mined'][0]
print("sample entry:", sample)
zc=collections.defaultdict(list)
for k in c:
    for e in c[k]:
        name=e[0]; z=e[4]; d=e[3]
        zc[name].append((k,z,d))
rows=[]
for name,vals in zc.items():
    nz=[v[1] for v in vals if isinstance(v[1],(int,float))]
    nd=[v[2] for v in vals if isinstance(v[2],(int,float))]
    rows.append((len(vals), (sum(nz)/len(nz) if nz else 0.0), (sum(nd)/len(nd) if nd else 0.0), name))
rows.sort(key=lambda x:(-x[0],-x[1]))
print("\n== TOP by consensus (nfam, meanz, meand) ==")
for n,ma,mn,name in rows[:30]:
    print("  nfam={:2d} meanz={:6.2f} meand={:8.4f}  {}".format(n,ma,mn,name))
```


```python
import os, json
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
c=json.load(open(WORK+"/consensus_all.json"))
print("keys:", list(c.keys()))
for k in c:
    arr=c[k]; print("\n== %s : %d entries =="%k, len(arr))
    # show top by last value (assume z)
    for e in arr[:6]:
        print("   ", e[0], "| n=",e[1], "c=",round(e[2],3),"d=",round(e[3],4),"z=",round(e[4],2))
# cross-family consensus: rank tensors by mean z across families
import collections
zc=collections.defaultdict(list)
for k in c:
    for e in c[k]:
        zc[e[0]].append((k,e[4],e[3]))
print("\n== TOP tensors by consensus (families, meanz, meand) ==")
rows=[]
for name,vals in zc.items():
    nz=[v[1] for v in vals if v[1] is not None]
    nd=[v[2] for v in vals]
    rows.append((len(vals), sum(nz)/max(1,len(nz)), sum(nd)/len(nd), name))
rows.sort(key=lambda x:(-x[0],-x[1]))
for n,ma,mn,name in rows[:25]:
    print("  fam=%d  meanz=%.2f  meand=%.4f  %s"%(n,ma,mn,name))
```


Free diagnostic: (a) localize where the mined edit's +0.6‑nat gold‑logprob gain sits (answer vs whole completion), and (b) build the 128‑problem file for a strength sweep (weighted toward original‑wrong, balanced by family) so the next pass gives a dose‑response on the mined competence direction.

```python
import os, json, numpy as np, pickle
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
a3=np.load(WORK+"/fwd_3/token_logprobs.npy"); a4=np.load(WORK+"/fwd_4/token_logprobs.npy")
items=json.load(open(WORK+"/tf_items2.json"))
d=a4-a3  # edited - original per token
valid=~np.isnan(d)
print("overall token mean delta (ed-orig) %.4f  (valid tok %d)"%(d[valid].mean(), valid.sum()))
# per-row last-C valid tokens
rowd=[]; taild=[]
for i in range(a3.shape[0]):
    m=~np.isnan(d[i]); idx=np.where(m)[0]
    if len(idx)==0: continue
    rowd.append(d[i][idx].mean())
    C=min(160,len(idx)); taild.append(d[i][idx[-C:]].mean())
rowd=np.array(rowd); taild=np.array(taild)
print("per-row MEAN over all valid tokens: mean=%.4f frac>0=%.3f"%(rowd.mean(),(rowd>0).mean()))
print("per-row MEAN over LAST<=160 tokens (completion-ish): mean=%.4f frac>0=%.3f"%(taild.mean(),(taild>0).mean()))
# by family for the completion-ish tail delta
import collections
fam=collections.defaultdict(list)
for it,t in zip(items,taild): fam[it['family']].append(t)
print("tail delta by family:")
for f,v in sorted(fam.items(), key=lambda x:-len(x[1])):
    print("  %-12s n=%4d  d=%.3f"%(f,len(v),np.mean(v)))

# ---- build 128-problem sweep file (weighted original-wrong, balanced family) ----
gold=pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
O={r['id']:r for r in (json.loads(l) for l in open(WORK+"/gen_2_original.jsonl"))}
ids=[i for i in O]
def famv(i): return O[i]['family']
import collections
# bucket wrong vs right by family
wrong=collections.defaultdict(list); right=collections.defaultdict(list)
for i in ids:
    (wrong if not O[i]['correct'] else right)[O[i]['family']].append(i)
sel=[]
# target counts to total 128, over-represent wrong
tgt=collections.Counter()
tot_wrong=sum(len(v) for v in wrong.values())
for f in wrong: tgt[f]=min(len(wrong[f]), max(2,int(110*len(wrong[f])/tot_wrong)))
# fill remaining with right
rem=128-sum(tgt.values())
tot_r=sum(len(v) for v in right.values())
for f in right: 
    add=min(len(right[f]), max(0,int(rem*len(right[f])/max(1,tot_r))))
    tgt[f]+=add
    rem-=add
out=[]
for f in tgt:
    out += wrong[f][:tgt[f]]
# top up to 128 with any not selected
for i in ids:
    if len(out)>=128: break
    if i not in out: out.append(i)
out=out[:128]
json.dump(out, open(WORK+"/sweep1_ids.json","w"))
print("\nsweep file written: %d ids, fam dist:"%len(out), dict(collections.Counter(famv(i) for i in out)))
print("orig-correct in selection: %d"%sum(1 for i in out if O[i]['correct']))
```
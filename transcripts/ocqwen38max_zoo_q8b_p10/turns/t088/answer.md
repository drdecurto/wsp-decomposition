```python
# Hypothesis: consensus_factors reconstructs adapter consensus directions; verify reconstruction relation and compare rank variants to current average delta.
import pickle, torch, json, os, math
WORKTOP="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
NESTED=WORKTOP+"/runs/ocqwen38max_zoo_q8b_p10/work"
cf=pickle.load(open(f"{NESTED}/consensus_factors.pkl","rb"))
print("tensors in cf:", len(cf), list(cf.keys()))
selected = ['model.layers.35.mlp.gate_proj.weight','model.layers.30.self_attn.o_proj.weight','model.layers.22.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.35.self_attn.o_proj.weight','model.layers.35.mlp.up_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.30.mlp.gate_proj.weight']

name="model.layers.35.mlp.gate_proj.weight"
S=cf[name]["S"]; L=cf[name]["L"]; Vt=cf[name]["Vt"]
print("S", S)
rec8 = L @ torch.diag(S) @ Vt
print("rec8 shape", rec8.shape, "norm", float(rec8.norm()))

# current edited delta for this tensor
from safetensors import safe_open
path=f"{WORKTOP}/edited/{name}.safetensors"
with safe_open(path, framework="pt") as f:
    cur=f.get_tensor("t").float()
orig=load_original(name)
delta=cur-orig
print("current delta norm", float(delta.norm()))
cos=torch.nn.functional.cosine_similarity(delta.flatten().unsqueeze(0), rec8.flatten().unsqueeze(0)).item()
print("cos(current delta, rec8)", cos)
# norm ratio
print("norm ratio rec8/current", float(rec8.norm()/delta.norm()))

# rank-1 rec
rec1 = (L[:, :1] * S[0]) @ Vt[:1, :]
cos1=torch.nn.functional.cosine_similarity(delta.flatten().unsqueeze(0), rec1.flatten().unsqueeze(0)).item()
print("rank1 norm", float(rec1.norm()), "cos with current", cos1, "explained", float((S[0]**2)/(S**2).sum()))
rec4 = L[:, :4] @ torch.diag(S[:4]) @ Vt[:4, :]
cos4=torch.nn.functional.cosine_similarity(delta.flatten().unsqueeze(0), rec4.flatten().unsqueeze(0)).item()
print("rank4 norm", float(rec4.norm()), "cos with current", cos4, "explained", float((S[:4]**2).sum()/(S**2).sum()))

# check if rec8 equals average adapter delta? compute average delta again for this name quickly using adapter_delta_factors maybe
full_adapters = [a for a in ADAPTERS if a not in ("v2_no_counterfactual", "v2_translated")]
avg=None; cnt=0
for a in full_adapters:
    try:
        d=adapter_delta(a,name)
        avg = d if avg is None else avg+d
        cnt += 1
        del d
    except Exception: pass
avg=avg/cnt
cos_avg_rec8=torch.nn.functional.cosine_similarity(avg.flatten().unsqueeze(0), rec8.flatten().unsqueeze(0)).item()
print("avg adapter norm", float(avg.norm()), "cos(avg, rec8)", cos_avg_rec8)
```
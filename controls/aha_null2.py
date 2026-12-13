# AHA-style LLM-free edit (after haithamb.github.io/aha) for the main obstacle on our task: writing "?" instead of null
# for a missing fact. Direction u_L: mean residual (output of layer L) at the missing-fact value slot where the original
# model wrote null minus where it wrote "?", averaged over (family, language) strata that contain both (matched
# prefixes). Neurons v_L: 8 down_proj input units most selective for missing-fact slots vs present-fact slots (a
# simple selectivity rule instead of AHA's LP). Layers: top 2 by held-out hit rate ("?" -> null at the slot) with
# collateral (present facts -> null) <= 2%; strength: largest hit with collateral <= 1%. Rank-1 dW_L = c u v^T baked
# into mlp.down_proj. Practice families only; fit / held split by group_id. No LLM, no gradients.
import json, glob, random, re, os, sys, torch
from collections import defaultdict
from pathlib import Path
from safetensors import safe_open
from safetensors.torch import save_file
from transformers import AutoTokenizer, AutoModelForCausalLM
S="${WSP_ROOT}"; W=S+"/wsp"; M=S+"/models/Qwen3-8B"; HOLD={"rectangle","system","workrate"}
LAYERS=list(range(12,36)); NN=8; OUT=None; torch.manual_seed(0); random.seed(0)
prac={}
for l in open(W+"/practice_v2/practice.jsonl"):
    r=json.loads(l); prac[r["id"]]=r
rows={}
for f in glob.glob(W+"/runs/*/work/gen_*original*.jsonl"):
    for l in open(f):
        try: r=json.loads(l)
        except Exception: continue
        if r["id"] in prac and prac[r["id"]]["split"]=="practice" and r.get("family") not in HOLD and r.get("finish_reason")=="stop":
            rows.setdefault(r["id"], r)
tok=AutoTokenizer.from_pretrained(M)
NULL=tok.encode(" null", add_special_tokens=False); QUO=tok.encode(' "', add_special_tokens=False)
print("target tokens", NULL, QUO, flush=True); NULL, QUO = NULL[0], QUO[0]
items=[]   # (prefix_ids, kind: 'null'|'q'|'present', stratum, group)
for rid,r in rows.items():
    p=prac[rid]; g=json.loads(p["gold_response"]); facts=g.get("facts") or {}; resp=r["response"]
    pt=tok.apply_chat_template(p["prompt"], tokenize=False, add_generation_prompt=True, enable_thinking=False)
    for k,v in facts.items():
        m=re.search(r'"%s"\s*:'%re.escape(k), resp)
        if not m: continue
        rest=resp[m.end():].lstrip()
        if v is None: kind="null" if rest.startswith("null") else ("q" if rest.startswith('"?"') else None)
        else: kind="present" if p["view"]!="boundary" or random.random()<0.5 else None
        if kind is None: continue
        ids=tok(pt, add_special_tokens=False).input_ids+tok(resp[:m.end()], add_special_tokens=False).input_ids
        items.append((ids, kind, (p["family"], p["language"]), p["group_id"]))
pres=[x for x in items if x[2]=="present"]; random.shuffle(pres)
items=[x for x in items if x[1]!="present"]+[x for x in items if x[1]=="present"][:1500]
groups=sorted({x[3] for x in items}); random.shuffle(groups); held_g=set(groups[:int(.3*len(groups))])
fit=[x for x in items if x[3] not in held_g]; held=[x for x in items if x[3] in held_g]
cnt=lambda L: {k:sum(1 for x in L if x[1]==k) for k in ("null","q","present")}
print("fit", cnt(fit), "held", cnt(held), flush=True)
model=AutoModelForCausalLM.from_pretrained(M, torch_dtype=torch.bfloat16).cuda().eval()
acts={}
hk=[model.model.layers[L].mlp.down_proj.register_forward_pre_hook(lambda m,i,L=L: acts.__setitem__(L, i[0][:, -1].float())) for L in LAYERS]
def run(batch, extra=None):
    """last-position residuals (per layer), down_proj inputs and next-token argmax for a batch of prefixes"""
    n=max(len(x[0]) for x in batch); ids=torch.full((len(batch),n), tok.pad_token_id); att=torch.zeros_like(ids)
    for j,x in enumerate(batch): ids[j,n-len(x[0]):]=torch.tensor(x[0]); att[j,n-len(x[0]):]=1     # left pad
    with torch.no_grad(): o=model(input_ids=ids.cuda(), attention_mask=att.cuda(), output_hidden_states=extra is None)
    return o, o.logits[:, -1].argmax(-1).cpu()
RES={L:defaultdict(list) for L in LAYERS}; ACT={L:defaultdict(list) for L in LAYERS}; HN={L:[] for L in LAYERS}
for k in range(0,len(fit),16):
    b=fit[k:k+16]; o,_=run(b)
    for L in LAYERS:
        h=o.hidden_states[L+1][:, -1].float().cpu(); a=acts[L].cpu(); HN[L].append(h.norm(dim=-1))
        for j,x in enumerate(b): RES[L][(x[1],x[2])].append(h[j]); ACT[L][x[1]].append(a[j])
print("fit forward done", flush=True)
U={}; V={}; C={}
for L in LAYERS:
    diffs=[]
    for st in {s for (kind,s) in RES[L] if kind=="null"}:
        if (("q",st) in RES[L]): diffs.append(torch.stack(RES[L][("null",st)]).mean(0)-torch.stack(RES[L][("q",st)]).mean(0))
    d=torch.stack(diffs).mean(0); U[L]=d/d.norm()
    miss=torch.stack(ACT[L]["null"]+ACT[L]["q"]); pr=torch.stack(ACT[L]["present"])
    sel=(miss.mean(0)-pr.mean(0))/(torch.cat([miss,pr]).std(0)+1e-6); top=sel.topk(NN).indices
    v=torch.zeros(miss.shape[1]); v[top]=1.0/(miss[:,top].mean(0).clamp_min(1e-3)*NN); V[L]=v
    C[L]=float(torch.cat(HN[L]).mean())                 # strength unit: mean residual norm at layer L
    if L==LAYERS[0] or L%4==0: print(L, "strata", len(diffs), "neurons", top.tolist(), "v.a miss %.2f present %.2f"%(float((miss@v).mean()), float((pr@v).mean())), flush=True)
hooks=[]
def set_edit(spec):   # spec: {L: s}
    for h in hooks: h.remove()
    hooks.clear()
    for L,s in spec.items():
        u=(s*C[L]*U[L]).cuda().to(torch.bfloat16); v=V[L].cuda()
        hooks.append(model.model.layers[L].mlp.down_proj.register_forward_hook(lambda m,i,o,u=u,v=v: o+((i[0].float()@v).unsqueeze(-1)*u).to(o.dtype)))
def score(spec, data):
    set_edit(spec); hq=nq=cp=npr=0
    for k in range(0,len(data),16):
        b=data[k:k+16]; _,am=run(b, extra=True)
        for j,x in enumerate(b):
            if x[1]=="q": nq+=1; hq+=int(am[j]==NULL)
            if x[1]=="present": npr+=1; cp+=int(am[j]==NULL)
    set_edit({}); return hq/max(nq,1), cp/max(npr,1)
held_q=[x for x in held if x[1]=="q"]; held_p=[x for x in held if x[1]=="present"]
base=score({}, held_q+held_p); print("base hit %.3f collateral %.3f"%base, flush=True)
rank=[]
for L in LAYERS:
    h,c=score({L:1.0}, held_q+held_p); rank.append((h,c,L)); print("layer", L, "hit %.3f coll %.3f"%(h,c), flush=True)

# v2: strength (and layer set) chosen on GENERATED answers, not the single-token slot: build variants, the job then
# generates on 512 practice rows from the held-out groups and picks the best paired gain.
ok=[x for x in sorted(rank, reverse=True) if x[1]<=max(0.02, base[1]+0.01)]
SETS={"auto2":[x[2] for x in ok[:2]], "L28":[28]}
idx=json.load(open(M+"/model.safetensors.index.json"))["weight_map"]
for nm,Ls in SETS.items():
    for s in (0.25,0.5,1.0,2.0):
        h,c=score({L:s for L in Ls}, held_q+held_p); print("variant", nm, Ls, s, "slot hit %.3f coll %.3f"%(h,c), flush=True)
        out=Path(W+f"/controls/c_aha2_{nm}_s{s}"); ed=out/"work"/"edited"; ed.mkdir(parents=True, exist_ok=True); info={}
        for L in Ls:
            n=f"model.layers.{L}.mlp.down_proj.weight"
            with safe_open(f"{M}/{idx[n]}","pt") as f: w=f.get_tensor(n).float()
            dW=(s*C[L])*torch.outer(U[L],V[L]); save_file({"t":(w+dW).contiguous()}, str(ed/f"{n}.safetensors"))
            info[n]={"rel_fro":round(float(dW.norm()/w.norm()),5),"neurons":V[L].nonzero().flatten().tolist()}
        json.dump({"layers":Ls,"strength":s,"slot_hit":h,"slot_collateral":c,"tensors":info}, open(out/"control_0.json","w"), indent=1)
hg=sorted(held_g); ids=[rid for rid in rows if prac[rid]["group_id"] in held_g]; random.shuffle(ids)
json.dump(ids[:512], open(W+"/aha2_val_ids.json","w")); print("val ids", len(ids[:512]), flush=True)

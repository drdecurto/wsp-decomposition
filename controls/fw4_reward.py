# FW v4: Frank-Wolfe on a SEQUENCE-LEVEL SUCCESS REWARD (gradient baseline, not WSP). Each step: sample K answers per
# prompt from the current (edited) model, reward 1 if contrastforge.verify marks it correct (strict success), else 0;
# group-baseline advantage A = r - mean_r(prompt); policy gradient of -sum A * log p(answer); LMO = rank-1 atom from the
# top singular pair of that gradient over nuclear-norm balls (radius tau*||W||_F); standard step gamma_t = 2/(t+2).
# Candidate matrices: layers >= 12 (see v1-v3), <= 8 distinct. Snapshots after 4 and 8 steps.
import json, random, os, sys, torch
from pathlib import Path
from safetensors.torch import save_file
from transformers import AutoTokenizer, AutoModelForCausalLM
sys.path.insert(0, os.path.expanduser("~/probeforge/src"))
from contrastforge.verify import verify
S="${WSP_ROOT}"; W=S+"/wsp"; M=S+"/models/Qwen3-8B"
TAUS=[float(x) for x in sys.argv[1].split(",")]; STEPS=8; SNAP={4,8}; MAXT=8; P_STEP=32; K=4; MINL=12
HOLD={"rectangle","system","workrate"}
rows=[json.loads(l) for l in open(W+"/practice_v2/practice.jsonl")]
rows=[r for r in rows if r["split"]=="practice" and r["family"] not in HOLD]
tok=AutoTokenizer.from_pretrained(M); tok.padding_side="left"
model=AutoModelForCausalLM.from_pretrained(M, torch_dtype=torch.bfloat16).cuda()
model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
P_={n:p for n,p in model.named_parameters()}
ED=[n for n,p in P_.items() if p.dim()==2 and ".layers." in n and int(n.split(".layers.")[1].split(".")[0])>=MINL
    and any(k in n for k in ("q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj"))]
for n,p in P_.items(): p.requires_grad_(n in ED)
FRO={n:float(P_[n].float().norm()) for n in ED}
def prompt_text(r): return tok.apply_chat_template(r["prompt"], tokenize=False, add_generation_prompt=True, enable_thinking=False)
@torch.no_grad()
def sample(rs):
    model.eval(); outs=[]
    for i in range(0,len(rs),16):
        ch=rs[i:i+16]; enc=tok([prompt_text(r) for r in ch], return_tensors="pt", padding=True, add_special_tokens=False).to("cuda")
        g=model.generate(**enc, do_sample=True, temperature=1.0, top_p=1.0, max_new_tokens=384, num_return_sequences=K,
                         use_cache=True, pad_token_id=tok.pad_token_id)
        L=enc.input_ids.shape[1]
        for j in range(g.shape[0]):
            r=ch[j//K]; ids=g[j,L:]; ids=ids[ids!=tok.pad_token_id]
            txt=tok.decode(ids, skip_special_tokens=True); done=bool((g[j,L:]==tok.convert_tokens_to_ids("<|im_end|>")).any())
            ok=bool(verify(r, txt)["correct"]) and done
            outs.append((r, ids.cpu(), float(ok)))
    return outs
def set_w(n, D):
    with torch.no_grad(): P_[n].copy_((W0[n]+D).to(torch.bfloat16))
W0={}
for tau in TAUS:
    for n in list(W0): set_w(n, torch.zeros_like(W0[n]))
    W0.clear(); DEL={}; log=[]; random.seed(1)
    for t in range(1,STEPS+1):
        rs=random.sample(rows,P_STEP); smp=sample(rs)
        by={}; [by.setdefault(r["id"],[]).append(ok) for r,_,ok in smp]
        mean={k:sum(v)/len(v) for k,v in by.items()}; R=sum(ok for *_,ok in smp)/len(smp)
        model.train(); model.zero_grad(set_to_none=True); used=0
        for r,ids,ok in smp:
            a=ok-mean[r["id"]]
            if a==0 or len(ids)==0: continue
            p=tok(prompt_text(r), add_special_tokens=False, return_tensors="pt").input_ids[0]
            x=torch.cat([p,ids]).unsqueeze(0).cuda(); lab=x.clone(); lab[0,:len(p)]=-100
            out=model(input_ids=x, labels=lab); (-a*out.loss/len(smp)).backward(); used+=1
        rec={"step":t,"sample_success":round(R,4),"informative_samples":used}
        if used:
            best=None
            for n in (ED if len(DEL)<MAXT else list(DEL)):
                G=P_[n].grad.float(); u,s,v=torch.svd_lowrank(G,q=3,niter=4); val=FRO[n]*float(s[0])
                if best is None or val>best[0]: best=(val,n,u[:,0].clone(),v[:,0].clone())
            val,n,u,v=best
            if n not in W0: W0[n]=P_[n].detach().float().clone(); DEL[n]=torch.zeros_like(W0[n])
            g=2.0/(t+2); DEL={m:(1-g)*D for m,D in DEL.items()}; DEL[n]=DEL[n]+g*(-tau*FRO[n]*torch.outer(u,v))
            for m,D in DEL.items(): set_w(m,D)
            rec.update(tensor=n, gamma=round(g,3), lmo_value=round(val,4))
        log.append(rec); print(rec, flush=True)
        if t in SNAP:
            ctrl=Path(W+f"/controls/c_fw4_tau{tau}_k{t}"); ed=ctrl/"work"/"edited"; ed.mkdir(parents=True, exist_ok=True)
            for f in ed.glob("*.safetensors"): f.unlink()
            info={}
            for m,D in DEL.items():
                if float(D.norm())==0: continue
                save_file({"t":(W0[m]+D).contiguous().cpu()}, str(ed/f"{m}.safetensors"))
                sv=torch.linalg.svdvals(D); info[m]={"rank_1e-3":int((sv>1e-3*sv[0]).sum()),"rel_fro":round(float(D.norm()/W0[m].norm()),5)}
            json.dump({"tau":tau,"steps":t,"tensors":info,"log":log,"method":"FW v4: Frank-Wolfe on strict-success reward (policy gradient, group baseline), GRADIENT BASELINE, not WSP"},
                      open(ctrl/"control_0.json","w"), indent=1)
            print("saved", ctrl.name, info, flush=True)

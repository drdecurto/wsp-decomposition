# Equal-budget GRADIENT baseline: block-coordinate Frank-Wolfe over nuclear-norm balls (one ball per weight matrix,
# radius tau * ||W_i||_F). The linear minimisation oracle of a nuclear-norm ball is a rank-1 atom -tau||W||_F u1 v1^T
# from the top singular pair of the gradient, so each step adds one rank-1 change to one matrix; at most 8 distinct
# matrices (same cap as the programmers). Loss: cross-entropy on gold responses of practice-split rows (families
# used for practice only); exact line search on a fixed held batch. Snapshots after 4, 8 and 16 steps.
import json, random, math, sys, time, torch
from pathlib import Path
from safetensors.torch import save_file
from transformers import AutoTokenizer, AutoModelForCausalLM
S="${WSP_ROOT}"; W=S+"/wsp"; M=S+"/models/Qwen3-8B"
TAUS=[float(x) for x in sys.argv[1].split(",")] if len(sys.argv)>1 else [0.02,0.05]
STEPS=16; SNAP={4,8,16}; MAXT=8; BATCH=64; MICRO=8; HOLD={"rectangle","system","workrate"}
rows=[json.loads(l) for l in open(W+"/practice_v2/practice.jsonl")]
rows=[r for r in rows if r["split"]=="practice" and r["family"] not in HOLD]
random.seed(0); random.shuffle(rows); held=rows[:BATCH]; pool=rows[BATCH:]
tok=AutoTokenizer.from_pretrained(M)
def target(r):
    # gold content in the model's OWN output format (key order status, answer, facts; indent 2), cut right after the
    # "explanation" key so the loss covers only the graded fields, not the gold's generic English explanation (v2: the
    # v1 loss on the raw compact gold string taught the gold layout and collapsed generation)
    g=json.loads(r["gold_response"]); d={"status":g["status"],"answer":g.get("answer",{}),"facts":g.get("facts",{})}
    t=json.dumps(d, indent=2, ensure_ascii=False)
    return t[:-2]+',\n  "explanation": "'
def enc(r):
    p=tok.apply_chat_template(r["prompt"], tokenize=False, add_generation_prompt=True, enable_thinking=False)
    a=tok(p, add_special_tokens=False).input_ids; b=tok(target(r), add_special_tokens=False).input_ids
    return torch.tensor(a+b), len(a)
model=AutoModelForCausalLM.from_pretrained(M, torch_dtype=torch.bfloat16).cuda(); model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False}); model.config.use_cache=False
P_={n:p for n,p in model.named_parameters()}
ED=[n for n,p in P_.items() if p.dim()==2 and ".layers." in n and any(k in n for k in ("q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj"))]
MINL=int(__import__("os").environ.get("FW_MINLAYER","0"))   # v3: layers < MINL excluded (L6 down_proj carries the
ED=[n for n in ED if int(n.split(".layers.")[1].split(".")[0])>=MINL]   # massive-activation path; v1/v2 collapsed there)
for n,p in P_.items(): p.requires_grad_(n in ED)
W0={}; FRO={n:float(P_[n].float().norm()) for n in ED}
def batch_loss(rs, grad):
    tot=0.0; ntok=0
    for i in range(0,len(rs),MICRO):
        xs=[enc(r) for r in rs[i:i+MICRO]]; L=max(len(x) for x,_ in xs)
        ids=torch.full((len(xs),L), tok.pad_token_id or 0); lab=torch.full((len(xs),L), -100); att=torch.zeros((len(xs),L),dtype=torch.long)
        for j,(x,n0) in enumerate(xs): ids[j,:len(x)]=x; lab[j,n0:len(x)]=x[n0:]; att[j,:len(x)]=1
        out=model(input_ids=ids.cuda(), attention_mask=att.cuda(), labels=lab.cuda())
        k=int((lab[:,1:]!=-100).sum()); ntok+=k
        if grad: (out.loss*k).backward()
        tot+=float(out.loss)*k
    return tot/ntok, ntok
def set_delta(n, D):
    with torch.no_grad(): P_[n].copy_((W0[n]+D).to(torch.bfloat16))
for tau in TAUS:
    for n in list(W0): set_delta(n, torch.zeros_like(W0[n]))       # reset between taus
    W0.clear(); DEL={}; log=[]
    with torch.no_grad(): base_held,_=batch_loss(held, False)
    print(f"tau {tau}: held loss {base_held:.4f}", flush=True)
    for t in range(1,STEPS+1):
        model.zero_grad(set_to_none=True); batch=random.sample(pool,BATCH)
        model.train(); lt,nt=batch_loss(batch, True); model.eval()
        cand=ED if len(DEL)<MAXT else list(DEL)
        best=None
        for n in cand:
            G=P_[n].grad.float()/nt
            u,s,v=torch.svd_lowrank(G,q=3,niter=4); val=FRO[n]*float(s[0])
            if best is None or val>best[0]: best=(val,n,u[:,0].clone(),v[:,0].clone())
        val,n,u,v=best
        if n not in W0: W0[n]=P_[n].detach().float().clone(); DEL[n]=torch.zeros_like(W0[n])
        Satom=-tau*FRO[n]*torch.outer(u,v)
        res=[]
        with torch.no_grad():
            for g in (0.0,0.1,0.25,0.5,0.75,1.0):
                set_delta(n,(1-g)*DEL[n]+g*Satom); res.append((batch_loss(held,False)[0],g))
        hl,g=min(res); DEL[n]=(1-g)*DEL[n]+g*Satom; set_delta(n,DEL[n])
        log.append({"step":t,"tensor":n,"gamma":g,"train_loss":round(lt,4),"held_loss":round(hl,4),"lmo_value":round(val,5)})
        print(log[-1], flush=True)
        if t in SNAP:
            ctrl=Path(W+f"/controls/c_fw{__import__('os').environ.get('FW_VER','2')}_tau{tau}_k{t}"); ed=ctrl/"work"/"edited"; ed.mkdir(parents=True, exist_ok=True)
            for f in ed.glob("*.safetensors"): f.unlink()
            info={}
            for m,D in DEL.items():
                if float(D.norm())==0: continue
                save_file({"t":(W0[m]+D).contiguous().cpu()}, str(ed/f"{m[len('model.'):] if False else m}.safetensors"))
                sv=torch.linalg.svdvals(D); info[m]={"rank_1e-3":int((sv>1e-3*sv[0]).sum()),"rel_fro":round(float(D.norm()/W0[m].norm()),5)}
            json.dump({"tau":tau,"steps":t,"tensors":info,"log":log,"held_loss_base":base_held,
                       "method":"block-coordinate Frank-Wolfe, nuclear-norm balls, CE on gold status/answer/facts in the model's own format, explanation masked (GRADIENT BASELINE, not WSP)"},
                      open(ctrl/"control_0.json","w"), indent=1)
            print("saved", ctrl.name, info, flush=True)

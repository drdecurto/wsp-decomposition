# Is Kimi's zoo_v5 edit (rank-1 updates of gate_proj L22-29) just a constant? For each layer, dW = s u v^T, so the gate
# pre-activation changes by s u (v.x). (1) measure v.x over tokens (CV); (2) replace the edit by the constant gate bias
# s u * mean(v.x) and generate on test_eval12 with HF; compare with the HF-generated original and edited model.
import json, sys, os, torch, math
from safetensors.torch import load_file
from transformers import AutoTokenizer, AutoModelForCausalLM
sys.path.insert(0, os.path.expanduser("~/probeforge/src")); from contrastforge.verify import verify
S="${WSP_ROOT}"; W=S+"/wsp"; M=S+"/models/Qwen3-8B"; R=W+"/runs/ockimi_zoo_v5_q8b_p10/work/edited"
mode=sys.argv[1]; out=sys.argv[2]
tok=AutoTokenizer.from_pretrained(M); tok.padding_side="left"
model=AutoModelForCausalLM.from_pretrained(M, torch_dtype=torch.bfloat16).cuda().eval()
LAY=list(range(22,30)); comp={}
for L in LAY:
    n=f"model.layers.{L}.mlp.gate_proj.weight"; e=load_file(f"{R}/{n}.safetensors")["t"].float()
    o=model.model.layers[L].mlp.gate_proj.weight.detach().float().cpu(); d=e-o
    U,Sv,Vh=torch.linalg.svd(d, full_matrices=False); comp[L]=(Sv[0].item(), U[:,0].clone(), Vh[0].clone(), e)
    print(L, "s1 %.4f energy1 %.4f"%(Sv[0], (Sv[0]**2/(Sv**2).sum()).item()), flush=True)
rows=[json.loads(l) for l in open(S+"/data/contrast13m_200/test_eval12.jsonl")]
def ptxt(r): return tok.apply_chat_template(r["prompt"], tokenize=False, add_generation_prompt=True, enable_thinking=False)
if mode in ("edited","bias","stats"):
    for L in LAY:                                   # install the true edit for 'edited'/'stats'
        with torch.no_grad(): model.model.layers[L].mlp.gate_proj.weight.copy_(comp[L][3].to(torch.bfloat16))
proj={L:[] for L in LAY}
if mode in ("stats","bias"):
    hs=[model.model.layers[L].mlp.gate_proj.register_forward_pre_hook(lambda m,i,L=L: proj[L].append((i[0][0].float()@comp[L][2].cuda()).cpu())) for L in LAY]
    pr=json.load(open(W+"/stats_rows.json")) if os.path.exists(W+"/stats_rows.json") else None
    # projections on practice prompts + the edited model's own greedy answers (teacher forced)
    prac=[json.loads(l) for l in open(W+"/practice_v2/practice.jsonl")][:20000:300]
    with torch.no_grad():
        for r in prac:
            ids=tok(ptxt(r), return_tensors="pt", add_special_tokens=False).input_ids.cuda()
            g=model.generate(ids, max_new_tokens=256, do_sample=False, pad_token_id=tok.pad_token_id)
            for L in LAY: proj[L].clear() if False else None
            model(g)
    for h in hs: h.remove()
    st={}
    for L in LAY:
        a=torch.cat(proj[L]); st[L]={"mean":a.mean().item(),"std":a.std().item(),"cv":(a.std()/a.mean().abs()).item(),"n_tokens":a.numel()}
        print("proj", L, st[L], flush=True)
    json.dump(st, open(out+".proj.json","w"), indent=1)
    if mode=="stats": sys.exit()
    for L in LAY:                                   # 'bias': remove the edit, add the constant gate bias instead
        with torch.no_grad(): model.model.layers[L].mlp.gate_proj.weight.copy_(comp[L][3].to(torch.bfloat16) - (comp[L][0]*torch.outer(comp[L][1],comp[L][2])).to(torch.bfloat16))
        b=(comp[L][0]*st[L]["mean"]*comp[L][1]).cuda().to(torch.bfloat16)
        model.model.layers[L].mlp.gate_proj.register_forward_hook(lambda m,i,o,b=b: o+b)
res=[]
with torch.no_grad():
    for k in range(0,len(rows),48):
        ch=rows[k:k+48]; enc=tok([ptxt(r) for r in ch], return_tensors="pt", padding=True, add_special_tokens=False).to("cuda")
        g=model.generate(**enc, max_new_tokens=512, do_sample=False, pad_token_id=tok.pad_token_id)
        for r,seq in zip(ch, g[:,enc.input_ids.shape[1]:]):
            fin=bool((seq==tok.convert_tokens_to_ids("<|im_end|>")).any()); txt=tok.decode(seq, skip_special_tokens=True)
            res.append({"id":r["id"],"group_id":r["group_id"],"view":r["view"],"ok":bool(verify(r,txt)["correct"]) and fin,"response":txt})
        print(k, flush=True)
json.dump(res, open(out,"w"))
print("ACC", mode, sum(x["ok"] for x in res)/len(res))

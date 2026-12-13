I've now fully recovered the state. Key recovered facts:
- Original model: 15.8% acc. wrong_answer 308 (≈46 "decimal-right" + ≈255 true compute errors), wrong_facts 61 (27 = writes `"?"` instead of `null`), wrong_status 48.
- Prompt-variant causal test (gen_3): A 15.5% → C (fraction-format reminder) 22.6% → D (compute-first + format) 42.9%. So two mechanisms matter: **fraction format** at answer values, and **compute-in-explanation-before-answer**.

Since the test uses the original prompts, I must deliver these via weights. Plan: a layer-35 MLP edit gated on digit-position neurons. First, free analysis of margins I already have (fwd_2) + weight geometry.```python
# FREE: (1) decision margins from fwd_2 at intpart/factsint/prevalue; (2) lm_head/W_down[35] geometry;
# (3) candidate edit vector c for '/'-boost + collateral; (4) pick 16 texts for the gate-finding pass
import json, collections, numpy as np, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
items=json.load(open(W+'/tf1_items.json'))
fmeta=json.load(open(W+'/fwd_2/meta.json')); ntok=np.array(fmeta['n_tokens'])
tki=np.load(W+'/fwd_2/topk_ids.npy'); tkl=np.load(W+'/fwd_2/topk_logprobs.npy')
ids_of=lambda s: tok.token_to_id(s)
T={'/':14,'.':13,'\n':ids_of('\n'),'\n\n':ids_of('\n\n'),'null':2921,'"':1}
print('token ids:',T, '| "}, id', ids_of('"},'), '| "\\n id', ids_of('"\n'))
def lastpos_analysis(prefix):
    out=collections.defaultdict(list)
    for i,it in enumerate(items):
        if not it['tag'].startswith(prefix): continue
        last=ntok[i]-1
        d={int(tki[i,last,k]):float(tkl[i,last,k]) for k in range(tki.shape[2])}
        top1=int(tki[i,last,0]); lp1=float(tkl[i,last,0])
        lpsl=d.get(T['/'], -30.0)
        out['margin_top1_over_slash'].append(lp1-lpsl)
        out['top1'].append(top1)
        out['lp_dot'].append(d.get(T['.'],-30.0)); out['lp_slash'].append(lpsl)
        out['lp_nl'].append(d.get(T['\n'],-30.0)); out['lp_dquote'].append(d.get(T['"'],-30.0))
        out['slash_in_top20'].append(T['/'] in d)
    return out
for pref in ['intpart','factsint','prevalue']:
    o=lastpos_analysis(pref)
    if not o['margin_top1_over_slash']: print(pref,'none'); continue
    m=np.array(o['margin_top1_over_slash'])
    print(f'\n== {pref}: n={len(m)}')
    print('  top1 tokens:', dict(collections.Counter(tok.decode([t]) for t in o['top1'])))
    print(f'  margin top1-over-slash: med={np.median(m):.2f} p25={np.percentile(m,25):.2f} p75={np.percentile(m,75):.2f} frac<8: {(m<8).mean():.2f} slash_in_top20={np.mean(o["slash_in_top20"]):.2f}')
    for k in ['lp_dot','lp_nl','lp_dquote']:
        d=np.array(o[k])-np.array(o['lp_slash'])
        print(f'  {k}-slash: med={np.median(d):.2f} p75={np.percentile(d,75):.2f}')
# 2) weight geometry
import torch
lmh=load_original('lm_head.weight').numpy()  # (151936,4096)
print('\nlm_head shape',lmh.shape)
rows={'/':lmh[14],'.':lmh[13]}
for s in ['\n','\n\n','null','facts','answer','status']:
    i=ids_of(s)
    if i is not None: rows[s]=lmh[i]
rn={k:float(np.linalg.norm(v)) for k,v in rows.items()}
print('row norms:',{k:round(v,3) for k,v in rn.items()})
# digits rows
dig=[lmh[ids_of(str(d))] for d in range(10)]
print('digit row norms med:',round(float(np.median([np.linalg.norm(r) for r in dig])),3))
# gram between key tokens
for a in rows:
    for b in rows:
        if a<b: print(f'  cos({a},{b})={float(rows[a]@rows[b]/(rn[a]*rn[b])):+.3f}')
# 3) candidate c: boost /, suppress . \n \n\n
cand={}
cand['c1']=lmh[14]/rn['/'] - lmh[13]/rn['.'] - lmh[T['\n']]/rn['\n'] - lmh[T['\n\n']]/rn['\n\n']
cand['c2']=lmh[14]/rn['/'] - lmh[13]/rn['.']
for name,c in cand.items():
    dl=lmh@c
    order=np.argsort(-dl)[:18]
    print(f'\n{name}: |c|={np.linalg.norm(c):.3f} dlogit[/]={dl[14]:+.2f} dlogit[.]={dl[13]:+.2f} dlogit[\\n]={dl[T["\\n"]]:+.2f}')
    print('  top affected:',[(tok.decode([int(i)]),round(float(dl[i]),2)) for i in order])
# 4) W_down[35] columns with fraction readout
wd=load_original('model.layers.35.mlp.down_proj.weight').numpy()
print('\nW_down[35] shape',wd.shape)
rj=wd.T@cand['c1']  # (12288,)
cn=np.argsort(-np.abs(rj))[:12]
print('top |readout on c1| neurons:',[(int(j),round(float(rj[j]),2),round(float(np.linalg.norm(wd[:,j])),2)) for j in cn])
```
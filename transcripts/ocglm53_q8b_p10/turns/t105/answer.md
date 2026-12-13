```python
# Pass 5 continued: fix newline ids via encode; complete fact_missing + keypos + hidden analysis
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
F=W+'/fwd_5'
texts=json.load(open(W+'/tf5_texts.json')); tmeta=json.load(open(W+'/tf5_meta.json'))
m5=json.load(open(F+'/meta.json')); ntok=np.array(m5['n_tokens'])
tki=np.load(F+'/topk_ids.npy'); tkl=np.load(F+'/topk_logprobs.npy')
H35=np.load(F+'/hidden_L35.npy'); A35=np.load(F+'/mlp_act_L35.npy')
ID=lambda s: (tok.encode(s).ids or [-1])[0]
NL=ID('\n'); NL2=ID('\n\n'); NULL=ID('null'); Q=ID('?'); QUOTE=ID('"')
print('NL',NL,'NL2',NL2,'NULL',NULL,'Q',Q,'QUOTE',QUOTE, 'slash',14,'dot',13)
groups=collections.defaultdict(list)
for i,m in enumerate(tmeta): groups[m['tag']].append(i)
def getlps(i):
    last=ntok[i]-1
    return {int(tki[i,last,k]):float(tkl[i,last,k]) for k in range(tki.shape[2])}, int(tki[i,last,0]), float(tkl[i,last,0])
# fact_missing detail
res=[(i,)+getlps(i) for i in groups['fact_missing']]
print('== fact_missing n=',len(res))
nm=[]
for i,d,top1,lp1 in res:
    nm.append(d.get(NULL,-30.0)-d.get(Q,-30.0))
    if len(nm)<=6:
        m=tmeta[i]
        print(f'  i={i} key={m.get("key")} top1={tok.decode([top1])!r} lp1={lp1:.2f} lp(null)={d.get(NULL,-30.0):.2f} lp(?)={d.get(Q,-30.0):.2f} lp(")={d.get(QUOTE,-30.0):.2f} lp(\\n)={d.get(NL,-30.0):.2f}')
nm=np.array(nm)
print(f'  lp(null)-lp(?): med={np.median(nm):.2f} p25={np.percentile(nm,25):.2f} p75={np.percentile(nm,75):.2f} count(null>?)={int((nm>0).sum())}/{len(nm)}')
# keypos margins
for tag,tgt in [('keypos_A','answer'),('keypos_A2','answer'),('keypos_E','facts'),('keypos_H','explanation'),('keypos4_E','answer')]:
    res=[(i,)+getlps(i) for i in groups[tag]]
    am=[lp1-d.get(ID(tgt),-30.0) for i,d,top1,lp1 in res]
    print(f'== {tag} n={len(res)} tgt={tgt} | margin top1-over-tgt: med={np.median(am):.2f} p75={np.percentile(am,75):.2f} count<8={sum(1 for x in am if x<8)}/{len(am)}')
    for i,d,top1,lp1 in res[:3]:
        print(f'   top1={tok.decode([top1])!r} lp1={lp1:.2f} lp(answer)={d.get(ID("answer"),-30.0):.2f} lp(facts)={d.get(ID("facts"),-30.0):.2f} lp(expl)={d.get(ID("explanation"),-30.0):.2f} lp(status)={d.get(ID("status"),-30.0):.2f}')
# note: 'explanation' token id
print("tok('explanation') ids:",tok.encode('explanation').ids)
# vstart2_A
res=[(i,)+getlps(i) for i in groups['vstart2_A']]
print('== vstart2_A n=',len(res),'top1:',dict(collections.Counter(tok.decode([t]) for _,_,t,_ in res)))
# statusval
res=[(i,)+getlps(i) for i in groups['statusval']]
print('== statusval top1:',dict(collections.Counter(tok.decode([t]) for _,_,t,_ in res)))
# after_den
res=[(i,)+getlps(i) for i in groups['after_den']]
print('== after_den top1:',dict(collections.Counter(tok.decode([t]) for _,_,t,_ in res)), '| lp(")-lp(/) med=',np.median([d.get(QUOTE,-30.0)-d.get(14,-30.0) for _,d,_,_ in res]))
# HIDDEN analysis: C-vs-A plan direction at vstart (frac-gold pairs)
hA=np.array([H35[i] for i in groups['vstart_A']]); hC=np.array([H35[i] for i in groups['vstart_C']])
idsA=[tmeta[i]['id'] for i in groups['vstart_A']]; idsC=[tmeta[i]['id'] for i in groups['vstart_C']]
print('pairs aligned:',idsA==idsC)
dc=np.mean(hC,axis=0)-np.mean(hA,axis=0); dcn=dc/np.linalg.norm(dc)
lmh=load_original('lm_head.weight').numpy()
dl=lmh@dcn
print('proj dc onto logits: dl[/]=',round(float(dl[14]),3),'dl[.]=',round(float(dl[13]),3),'dl[\\n]=',round(float(dl[NL]),3),'dl[\\n\\n]=',round(float(dl[NL2]),3),'dl["]=',round(float(dl[QUOTE]),3))
top=np.argsort(-dl)[:12]; print(' top:',[(tok.decode([int(i)]),round(float(dl[i]),2)) for i in top])
# is dc aligned with u_slash-u_dot?
u=lmh[14]-lmh[13]; un=u/np.linalg.norm(u)
print('cos(dc,u_slash-u_dot)=',round(float(dcn@un),3))
# per-position margin along dc: does dc-projected margin distinguish C from A?
pA=hA@dcn; pC=hC@dcn
print('proj C-A per pair: med',np.median(pC-pA),'p25',np.percentile(pC-pA,25),'p75',np.percentile(pC-pA,75))
# ALSO: margin u·h at vstart_A vs vstart_C (logit diff /-.)
mA=hA@un; mC=hC@un
print('u·h: A med',np.median(mA),'C med',np.median(mC))
# MLP act L35: find neurons with high variance across all positions (candidate gating)
print('\nA35 stats: shape',A35.shape,'nonzero frac',float((A35!=0).mean()))
nz=(A35!=0).sum(axis=0)
topnz=np.argsort(-nz)[:15]
print('most-active neurons (count of 451 positions):',[(int(j),int(nz[j])) for j in topnz])
# activation at intpart positions (where '.' is chosen): which neurons fire?
ip=[i for i in groups['intpart']]
A_ip=A35[ip]
mu_ip=A_ip.mean(axis=0)
act=np.argsort(-mu_ip)[:15]
print('top mean act at intpart:',[(int(j),round(float(mu_ip[j]),2),int(nz[j])) for j in act])
# compare to other positions
oth=[i for i in range(len(tmeta)) if tmeta[i]['tag'] in ('expl_mid','fact_present','keypos_A','keypos_E')]
A_oth=A35[oth]; mu_oth=A_oth.mean(axis=0)
diff=mu_ip-mu_oth
print('top (intpart - other) mean act:',[(int(j),round(float(diff[j]),2)) for j in np.argsort(-diff)[:15]])
print('bottom (intpart - other):',[(int(j),round(float(diff[j]),2)) for j in np.argsort(diff)[:10]])
```
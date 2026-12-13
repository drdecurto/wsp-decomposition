```python
# ANALYZE pass 5: margins by position; verify E2 threshold semantics; hidden-35 direction differences
import json, collections, numpy as np, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
F=W+'/fwd_5'
texts=json.load(open(W+'/tf5_texts.json')); tmeta=json.load(open(W+'/tf5_meta.json'))
m5=json.load(open(F+'/meta.json')); ntok=np.array(m5['n_tokens'])
tki=np.load(F+'/topk_ids.npy'); tkl=np.load(F+'/topk_logprobs.npy')
tl=np.load(F+'/token_logprobs.npy')
H35=np.load(F+'/hidden_L35.npy'); A35=np.load(F+'/mlp_act_L35.npy')
print('shapes',tki.shape,tl.shape,H35.shape,A35.shape)
IDI={s:tok.token_to_id(s) for s in ['/','.','null','?','facts','answer','explanation','status','","','"','1','9']}
IDN={s:tok.token_to_id(s) for s in ['\n','\n\n','"}','"},','",\n']}
print('ids:',IDI,IDN)
def getlps(i):
    last=ntok[i]-1
    return {int(tki[i,last,k]):float(tkl[i,last,k]) for k in range(tki.shape[2])}, int(tki[i,last,0]), float(tkl[i,last,0])
def lp(i,tid):
    d,_,_=getlps(i)
    return d.get(tid,-30.0)
groups=collections.defaultdict(list)
for i,m in enumerate(tmeta): groups[m['tag']].append(i)
def summarize(tag, show=6):
    idxs=groups[tag]
    if not idxs: print(tag,'none'); return
    res=[]
    for i in idxs:
        d,top1,lp1=getlps(i)
        res.append((i,d,top1,lp1))
    print(f'== {tag} n={len(res)}')
    # top1 tokens
    print('   top1:',dict(collections.Counter(tok.decode([t]) for _,_,t,_ in res)))
    if tag in ('vstart_A','vstart_C','vstart_A_int','vstart_C_int'):
        # gold numerator first digit from meta
        gm={m['id']:m for m in tmeta}
        for i,d,top1,lp1 in res[:show]:
            m=tmeta[i]; gv=m.get('goldval','')
            num=gv.split('/')[0]
            fd=num[0] if num else '?'
            fdid=IDI.get(fd)
            print(f'   i={i} gold={gv[:14]} firstdig={fd} lp(firstdig)={d.get(fdid,-30.0):.2f} top1={tok.decode([top1])!r} lp1={lp1:.2f} lp(/)={d.get(14,-30.0):.2f} lp(.)={d.get(13,-30.0):.2f}')
        # aggregate: lp of numerator first digit, margin top1-firstdig
        fds=[]; m_sl=[]; m_dot=[]
        for i,d,top1,lp1 in res:
            m=tmeta[i]; gv=m.get('goldval',''); num=gv.split('/')[0]; fd=num[0] if num else None
            if fd and IDI.get(fd) is not None:
                fds.append(lp1-d.get(IDI[fd],-30.0))
                m_sl.append(d.get(14,-30.0)); m_dot.append(d.get(13,-30.0))
        if fds: print(f'   margin top1-over-firstdigit: med={np.median(fds):.2f} p75={np.percentile(fds,75):.2f} | lp(/) med={np.median(m_sl):.2f} lp(.) med={np.median(m_dot):.2f}')
    if tag in ('intpart','midint','num_done','expl_num2','intans_done','facts_int_done','after_den','fact_present','expl_after_num','expl_mid'):
        mm=[]
        for i,d,top1,lp1 in res:
            mm.append((d.get(13,-30.0)-d.get(14,-30.0), d.get(IDN['\n'],-30.0)-d.get(14,-30.0), d.get(IDN['\n\n'],-30.0)-d.get(14,-30.0), d.get(1,-30.0)-d.get(14,-30.0)))
        mm=np.array(mm)
        print(f'   lp(.)-/ med={np.median(mm[:,0]):.2f} | lp(\\n)-/ med={np.median(mm[:,1]):.2f} | lp(\\n\\n)-/ med={np.median(mm[:,2]):.2f} | lp(")-/ med={np.median(mm[:,3]):.2f}')
        print(f'   p25 dot-margin={np.percentile(mm[:,0],25):.2f} p75={np.percentile(mm[:,0],75):.2f} | count(dot>/)={int((mm[:,0]>0).sum())}/{len(mm)}')
        # top20 contains slash?
        print(f'   slash_in_top20={sum(1 for i,d,t,l in res if 14 in d)}/{len(res)}')
    if tag in ('fact_missing',):
        for i,d,top1,lp1 in res[:4]:
            print(f'   i={i} top1={tok.decode([top1])!r} lp1={lp1:.2f} lp(null)={d.get(IDI["null"],-30.0):.2f} lp(?)={d.get(30,-30.0):.2f} lp(\\n)={d.get(IDN["\\n"],-30.0):.2f}')
        nullm=[r[1].get(IDI['null'],-30.0)-r[1].get(30,-30.0) for r in res]
        print(f'   lp(null)-lp(?) med={np.median(nullm):.2f} p75={np.percentile(nullm,75):.2f} count(null>?)={sum(1 for x in nullm if x>0)}/{len(nullm)}')
    if tag.startswith('keypos'):
        for i,d,top1,lp1 in res[:5]:
            print(f'   i={i} top1={tok.decode([top1])!r} lp1={lp1:.2f} lp(answer)={d.get(IDI["answer"],-30.0):.2f} lp(facts)={d.get(IDI["facts"],-30.0):.2f} lp(explanation)={d.get(IDI["explanation"],-30.0):.2f}')
        am=[]
        for i,d,top1,lp1 in res:
            tgt={'keypos_A':'answer','keypos_A2':'answer','keypos_E':'facts','keypos_H':'explanation','keypos4_E':'answer'}[tag]
            am.append(lp1-d.get(IDI[tgt],-30.0))
        print(f'   margin top1-over-{tgt}: med={np.median(am):.2f} p75={np.percentile(am,75):.2f} count<8={sum(1 for x in am if x<8)}/{len(am)}')
for tag in ['vstart_A','vstart_C','vstart_A_int','vstart_C_int','intpart','num_done','expl_num2','expl_mid','expl_after_num','intans_done','facts_int_done','fact_present','fact_missing','after_den','keypos_A','keypos_A2','keypos_E','keypos_H','keypos4_E','vstart2_A','statusval']:
    summarize(tag)
# hidden-35 direction: C-vs-A plan difference at vstart (frac-gold only)
def hset(tag):
    return np.array([H35[i] for i in groups[tag]])
hA=hset('vstart_A'); hC=hset('vstart_C'); hAi=hset('vstart_A_int'); hCi=hset('vstart_C_int')
print('\nH35 dims: A',hA.shape,'C',hC.shape)
# NOTE: vstart_A and vstart_C pairs are aligned by construction (same problems, same prefix, only user prompt differs)
idsA=[tmeta[i]['id'] for i in groups['vstart_A']]; idsC=[tmeta[i]['id'] for i in groups['vstart_C']]
print('aligned pairs:',idsA==idsC)
dvec=(hC-hA)
print('C-A diff: norm med',np.median(np.linalg.norm(dvec,axis=1)))
# direction from mean difference
dc=np.mean(hC,axis=0)-np.mean(hA,axis=0)
dc_n=dc/np.linalg.norm(dc)
lmh=load_original('lm_head.weight').numpy()
dl=lmh@dc_n
top=np.argsort(-dl)[:15]; bot=np.argsort(dl)[:15]
print('proj dc on lm_head top:',[(tok.decode([int(i)]),round(float(dl[i]),2)) for i in top])
print('                          bot:',[(tok.decode([int(i)]),round(float(dl[i]),2)) for i in bot])
print('dl[/]=',round(float(dl[14]),3),'dl[.]=',round(float(dl[13]),3),'dl[\\n]=',round(float(dl[IDN["\\n"]]),3),'dl[\\n\\n]=',round(float(dl[IDN["\\n\\n"]]),3))
# margin distributions for threshold planning
print('\n== margins at intpart positions (for edit sizing) ==')
for tag in ['intpart','num_done','expl_num2']:
    idxs=groups[tag]; rows=[]
    for i in idxs:
        d,_,_=getlps(i)
        rows.append((d.get(13,-30.0), d.get(14,-30.0), d.get(IDN['\n'],-30.0)))
    rows=np.array(rows)
    print(f' {tag}: lp(.)-lp(/) med={np.median(rows[:,0]-rows[:,1]):.2f} p25={np.percentile(rows[:,0]-rows[:,1],25):.2f} p75={np.percentile(rows[:,0]-rows[:,1],75):.2f} | lp(\\n)-lp(/) med={np.median(rows[:,2]-rows[:,1]):.2f}')
```
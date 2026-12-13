```python
# Analyze fwd_6 per-position topk at the decision (last) position for each tag:
# missfact/presfact/solfact (after '":'), ansval (after '"key": "'), statuspos (after '"status": "')
import json, os, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
F=W+'/fwd_6'
tmeta=json.load(open(W+'/tf7_meta.json'))
m6=json.load(open(F+'/meta.json')); ntok=np.array(m6['n_tokens'])
tki=np.load(F+'/topk_ids.npy'); tkl=np.load(F+'/topk_logprobs.npy')
print('shapes',tki.shape)
ids={'null_sp':tok.token_to_id(' null'),'quote_sp':tok.token_to_id(' \"'),'qmark_q':tok.token_to_id(' \"?'),
     'null':tok.token_to_id('null'),'q_sp':tok.token_to_id(' ?'),'s':tok.token_to_id('s'),'ne':tok.token_to_id('ne'),
     'un':tok.token_to_id('un'),'so':tok.token_to_id('so'),'facts':tok.token_to_id('facts'),'answer':tok.token_to_id('answer'),
     'ex':tok.token_to_id('ex'),'in':tok.token_to_id('in')}
print('ids',ids)
tags=collections.defaultdict(list)
for i,m in enumerate(tmeta): tags[m['tag']].append(i)
def lastpos(i): return ntok[i]-1
def lps(i):
    t=lastpos(i)
    return {int(tki[i,t,k]):float(tkl[i,t,k]) for k in range(tki.shape[2])}
def top1s(i):
    t=lastpos(i); return tok.decode([int(tki[i,t,0])]), float(tkl[i,t,0])
for tag in ['missfact','presfact','solfact']:
    idxs=tags[tag]
    top1=collections.Counter(tok.decode([int(tki[i,lastpos(i),0])]) for i in idxs)
    marg=[lps(i).get(ids['null_sp'],-40)-lps(i).get(ids['quote_sp'],-40) for i in idxs]
    marg=np.array(marg)
    print(f'== {tag} n={len(idxs)} top1={dict(top1)}')
    print(f'   lp(null_sp)-lp(quote_sp): med={np.median(marg):.2f} p25={np.percentile(marg,25):.2f} p75={np.percentile(marg,75):.2f} frac_null_wins={(marg>0).mean():.2f}')
# ansval: what does model start the value with; compare with gold numerator first chars
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
idxs=tags['ansval']; res=[]
for i in idxs:
    m=tmeta[i]; g=json.loads(prac[m['id']]['gold_response']); gv=str(list(g['answer'].values())[0])
    t1,l1=top1s(i); d=lps(i)
    # gold value first token(s)
    ft=tok.encode(gv).ids[0]
    res.append((m['fam'],gv[:12],tok.decode([ft]),float(d.get(ft,-40)),t1,l1))
print('== ansval (gold value start vs top1):')
for fam,gv,ft,lfg,t1,l1 in res[:12]: print(f'   {fam} gold={gv} goldstart={ft!r} lp={lfg:.2f} top1={t1!r} lp1={l1:.2f}')
cnt=collections.Counter((fam, lfg>-8) for fam,_,_,lfg,_,_ in res)
print('   gold-start-in-top8 by fam:',dict(cnt))
# statuspos: top1 vs expected status
idxs=tags['statuspos']; sc=collections.Counter()
for i in idxs:
    m=tmeta[i]; t1,l1=top1s(i); d=lps(i)
    est=m['status']
    first={'solved':'s','needs_clarification':'ne','infeasible':'in','unbounded':'un'}[est]
    lpfirst=d.get(ids[first],-40)
    sc[(est,t1,lpfirst>-6)]+=1
print('== statuspos (expected, top1, gold-first-token-in-top6):')
for k,v in sc.most_common(): print('  ',k,v)
```
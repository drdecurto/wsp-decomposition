State fully recovered. Now I understand the previous session's findings: accuracy 81/512; by family affine 41/68, rate 21/70, but mean/product/variance/energy ≈ 0; ~86 rows are value-right-but-decimal-formatted (float-repr like `8502.555555555556` vs gold `76523/9`); boundary unbounded→solved 25/26. The plan file `best_list.json` + `code_24.py` should tell me what tf2's probes (status/keysel/cascade) were designed to measure. First I must also pin down the topk array indexing (my CAL output was ambiguous). One free block:```python
# Recover plan + tf2 construction + resolve fwd_2 indexing + tokenizer facts
import json, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print('=== code_24.py (first 1400) ==='); print(open(W+'/.kq/code_24.py').read()[:1400])
b=json.load(open(W+'/best_list.json'))
for k in ['plan_A','plan_B','plan_C']:
    print('=== %s ==='%k, str(b[k])[:350])
F2=W+'/fwd_2'; meta=json.load(open(F2+'/meta.json')); nt=meta['n_tokens']
items=json.load(open(W+'/tf1_items.json'))
tl=np.load(F2+'/token_logprobs.npy'); tki=np.load(F2+'/topk_ids.npy'); tkl=np.load(F2+'/topk_logprobs.npy')
dec=tok.decode
print('=== indexing calibration ===')
for i in [0,1,2]:
    it=items[i]; n=nt[i]
    nan=np.where(np.isnan(tl[i]))[0]
    fnan = int(nan[0]) if len(nan) else -1
    print('i=%d %s n=%d firstNaN(tl)=%d compl_tail=%r ctok=%d'%(
        i,it['tag'][:14],n,fnan,it['completion'][-22:],len(tok.encode(it['completion']))))
    for t in range(fnan-3,fnan+2):
        if 0<=t<tki.shape[1]:
            tops=[(dec([int(x)]),round(float(l),1)) for x,l in zip(tki[i,t][:3],tkl[i,t][:3])]
            print('   t=%d %s'%(t,tops))
# does tl[i,t] match topk at t or t-1?
for i,t in [(2,195),(1,199)]:
    v=tl[i,t]
    m195=[j for j in range(20) if abs(tkl[i,t,j]-v)<1e-4]
    m194=[j for j in range(20) if abs(tkl[i,t-1,j]-v)<1e-4]
    print('tl[%d,%d]=%.2f match@t:%s match@t-1:%s'%(i,t,v,m195,m194))
print('=== tokenizer ===')
for s in ['76523/9','8502.555555555556','38703/13','"x": "']:
    ids=tok.encode(s); print(repr(s),'->',[dec([int(x)]) for x in ids])
print('=== example problem 57c68450 ===')
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
pr=byid['57c6845018d742f72462f60d']
print('GOLD:',pr['gold_response'][:180])
resp=json.load(open(W+'/gen1_responses.json'))['57c6845018d742f72462f60d']
print('MODEL:',resp[:180])
```
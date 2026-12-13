code_24.py doesn't exist (that run failed) — I need try/except guards so one missing file doesn't kill the whole block:```python
# Recover plan + tf2 construction + resolve fwd_2 indexing + tokenizer facts (guarded)
import json, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
def rd(p,n=1400):
    try: return open(p).read()[:n]
    except Exception as e: return 'ERR %s'%e
print('=== code_20/21 tail (tf2 build) ===')
for c in ['code_20.py','code_19.py','code_18.py']:
    print('--- %s ---'%c); print(rd(f'{W}/.kq/{c}',900))
b=json.load(open(W+'/best_list.json'))
for k in ['plan_A','plan_B','plan_C']:
    print('=== %s ==='%k, str(b[k])[:400])
F2=W+'/fwd_2'; meta=json.load(open(F2+'/meta.json')); nt=meta['n_tokens']
items=json.load(open(W+'/tf1_items.json'))
tl=np.load(F2+'/token_logprobs.npy'); tki=np.load(F2+'/topk_ids.npy'); tkl=np.load(F2+'/topk_logprobs.npy')
dec=tok.decode
print('=== indexing calibration (i=0..2) ===')
for i in range(3):
    it=items[i]; n=nt[i]
    nan=np.where(np.isnan(tl[i]))[0]; fnan=int(nan[0]) if len(nan) else -1
    print('i=%d %s n=%d firstNaN(tl)=%d compl_tail=%r ctok=%d'%(i,it['tag'][:14],n,fnan,it['completion'][-20:],len(tok.encode(it['completion']))))
    for t in range(fnan-2,fnan+1):
        if 0<=t<tki.shape[1]:
            print('   t=%d %s'%(t,[(dec([int(x)]),round(float(l),1)) for x,l in zip(tki[i,t][:3],tkl[i,t][:3])]))
for i,t in [(2,195),(1,199)]:
    v=tl[i,t]
    print('tl[%d,%d]=%.2f match@t:%s match@t-1:%s'%(i,t,v,[j for j in range(20) if abs(tkl[i,t,j]-v)<1e-4],[j for j in range(20) if abs(tkl[i,t-1,j]-v)<1e-4]))
print('=== tokenizer ===')
for s in ['76523/9','8502.555555555556','"x": "']:
    print(repr(s),'->',[dec([int(x)]) for x in tok.encode(s)])
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
pr=byid['57c6845018d742f72462f60d']
print('GOLD:',pr['gold_response'][:170])
print('MODEL:',json.load(open(W+'/gen1_responses.json'))['57c6845018d742f72462f60d'][:170])
```
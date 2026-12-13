```python
# clarify fine-tag positions: tails + top1 + lp('/') per tag; A vs C prompt; reload fwd6 acts; unparse rows
import json, numpy as np, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
T5=json.load(open(W+'/tf5_texts.json')); pi=json.load(open(W+'/probe_items.json'))
SLASH=14; NUL=9448
def lp_at5(i,tid):
    r=np.where(tk5[i]==tid)[0]; return float(tl5[i][r[0]]) if len(r) else None
fine=collections.defaultdict(list)
for i,tg in enumerate(tags): fine[tg].append(i)
for tg in ['intpart','num_done','intans_done','after_den','facts_int_done','expl_num2','expl_after_num']:
    idx=fine[tg]
    tops=collections.Counter(int(tk5[i][0]) for i in idx)
    print('== %s n=%d top1 %s'%(tg,len(idx),tops.most_common(5)))
    for i in idx[:3]:
        tail=T5[i][-30:]
        iscq='p/q' in T5[i][:T5[i].find('<|im_start|>assistant')]
        lsl=lp_at5(i,SLASH); t1=float(tl5[i][0])
        print('   tail %r C=%s top1 %d lp %.2f lp/ %s gap %s'%(tail,iscq,int(tk5[i][0]),t1,('%.2f'%lsl) if lsl is not None else 'NA', ('%.2f'%(t1-lsl)) if lsl is not None else 'NA'))
# reload fwd_6 acts array
m6arr=np.load(W+'/fwd_6/mlp_act_L35.npy'); print('m6arr', m6arr.shape, 'mean|act| of 10002 %.4f 10596 %.4f'%(np.abs(m6arr[:,10002]).mean(), np.abs(m6arr[:,10596]).mean()))
# unparse rows in gen_1: what do they look like
rows=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
prac={}
for l in open('$GROUP/user/cf/wsp/practice/practice.jsonl'.replace('user','user')):
    r=json.loads(l); prac[r['id']]=r
n=0
for r in rows:
    if not r['correct']:
        try: json.loads(r['response'])
        except Exception:
            n+=1
            if n<=3: print('UNPARSE:', r['id'], prac[r['id']]['view'], repr(r['response'][:120]))
print('unparse total', n)
```
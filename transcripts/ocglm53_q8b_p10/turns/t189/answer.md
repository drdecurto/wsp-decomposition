```python
# STATUS CONFUSION: size the "wrong status" opportunity (test boundary view = needs_clarification by construction)
import json, collections, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
def model_status(resp):
    try: return json.loads(resp).get('status')
    except Exception: pass
    m=re.search(r'"status"\s*:\s*"([a-z_]+)"', resp)
    return m.group(1) if m else None
for g in ['gen_1','gen_3','gen_4']:
    rs=[json.loads(l) for l in open(W+f'/{g}.jsonl')]
    cm=collections.Counter(); acc=collections.defaultdict(lambda:[0,0])
    for r in rs:
        es=r['expected_status']; ms=model_status(r['response'])
        cm[(es,ms)]+=1
        acc[es][1]+=1
        if r['correct'] in (True,'True'): acc[es][0]+=1
    print('=====',g)
    for k in sorted(acc): print(f'  expected {k}: {acc[k][0]}/{acc[k][1]} = {acc[k][0]/acc[k][1]:.2f}')
    es_order=sorted(set(x[0] for x in cm))
    print('  confus (rows->cols model status):', es_order, sorted(set(x[1] for x in cm)))
    for es in es_order:
        print('   ',es, {ms:cm[(es,ms)] for ms in sorted(set(x[1] for x in cm)) if cm[(es,ms)]>0})
# sample needs-expected failures from gen_1 (original prompt)
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
need=[r for r in g1 if r['expected_status']=='needs_clarification' and r['correct'] not in (True,'True')]
print('\nneeds-expected failures:',len(need),'of',sum(1 for r in g1 if r['expected_status']=='needs_clarification'))
for r in need[:6]:
    gold=json.loads(byid[r['id']]['gold_response'])
    print('---',r['language'],r['view'],r['family'],'failure',r['failure'])
    print('  gold facts:',gold['facts'])
    print('  model resp:',r['response'][:260].replace('\n',' '))
# and the user prompt of one needs problem
r0=need[0]
print('\nUSER PROMPT (needs):',byid[r0['id']]['prompt'][1]['content'][:400])
```
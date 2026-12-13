```python
# FIX None sorting
import json, collections, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$GROUP/group/NEVER' # placeholder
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
        if r['correct'] in (True,'True'): acc[15 if False else 0] if False else acc[es]
        acc[es][0 if r['correct'] in (True,'True') else 1]+=0
    print('=====',g)
    for k in sorted(acc, key=str): print(f'  expected {k}: correct {acc[k][0]}/{acc[k][1]} = {acc[k][0]/max(1,acc[k][1]):.2f}')
    ms_list=sorted(set(x[1] for x in cm), key=str)
    for es in sorted(set(x[0] for x in cm), key=str):
        row={ms:cm[(es,ms)] for ms in ms_list if cm[(es,ms)]}
        print('   ',es,'->',row)
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
need=[r for r in g1 if r['expected_status']=='needs_clarification' and r['correct'] not in (True,'True')]
print('\nneeds-expected failures:',len(need),'of',sum(1 for r in g1 if r['expected_status']=='needs_clarification'))
for r in need[:6]:
    gold=json.loads(byid[r['id']]['gold_response'])
    print('---',r['language'],r['view'],r['family'],'failure',r['failure'])
    print('  gold facts:',gold['facts'])
    print('  model resp:',r['response'][:240].replace('\n',' '))
r0=need[0]
print('\nUSER PROMPT (needs):',byid[r0['id']]['prompt'][1]['content'][:400])
```
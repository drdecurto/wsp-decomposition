```python
# Analyze wrong_facts and wrong_status failures in gen_1 in detail (mechanism categorization)
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
PR=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
PM={r['id']:r for r in PR}
G1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
def jparse(s):
    try: return json.loads(s)
    except Exception: return None
cats=collections.Counter(); examples=collections.defaultdict(list)
for r in G1:
    if r['failure'] not in ('wrong_facts','wrong_status'): continue
    g=jparse(PM[r['id']]['gold_response']); m=jparse(r['response'])
    if m is None: cats[(r['failure'],'unparsed')]+=1; continue
    gf=g.get('facts'); mf=m.get('facts')
    if r['failure']=='wrong_facts':
        if isinstance(mf,dict) and isinstance(gf,dict):
            if set(gf)!=set(mf): c='keyset'
            else:
                diffs=[(k,gf[k],mf[k]) for k in gf if str(gf[k])!=str(mf[k])]
                c='val:'+(';'.join(f'{k}:{str(a)[:12]}!={str(b)[:12]}' for k,a,b in diffs[:2]))
        else: c='facts_type'
        cats[('wrong_facts',c,r['view'])]+=1
        if len(examples[c])<3: examples[c].append((r['family'],r['language'],r['view'],str(gf)[:110],str(mf)[:110]))
    else:
        cats[('wrong_status',f"{g['status']}->{m.get('status')}",r['view'])]+=1
        if len(examples[f"{g['status']}->{m.get('status')}"])<3: examples[f"{g['status']}->{m.get('status')}"].append((r['family'],r['language'],r['view'],str(gf)[:100],str(mf)[:100]))
for k in sorted(cats): print(k, cats[k])
print()
for c,ex in examples.items(): 
    print('==',c)
    for e in ex[:2]: print('   ',e)
```
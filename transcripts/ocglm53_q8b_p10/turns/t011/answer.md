Key insight: 44 failures are pure FORMAT (right value, rounded decimal instead of exact fraction like "76523/9"), and ~264 are true computation errors. Let me examine wrong_facts and wrong_status for systematic patterns.```python
# Examine wrong_facts and wrong_status diffs (systematic patterns?)
import json, collections
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
wf=[g for g in G if g['failure'] and 'wrong_facts' in g['failure'].split('+')]
print('N wrong_facts',len(wf))
for g in wf[:10]:
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); m=pm(g['response'])
    mf=(m or {}).get('facts'); gf=gold.get('facts')
    print('WF %-9s %-8s %s'%(pr['family'],pr['view'][:8],pr['language']))
    print('   M:',json.dumps(mf,ensure_ascii=False)[:150])
    print('   G:',json.dumps(gf,ensure_ascii=False)[:150])
ws=[g for g in G if g['failure'] and 'wrong_status' in g['failure'].split('+')]
print('N wrong_status',len(ws))
conf=collections.Counter()
for g in ws:
    pr=byid[g['id']]; m=pm(g['response']); gold=json.loads(pr['gold_response'])
    conf[((m or {}).get('status'),gold['status'])]+=1
print('STATUS CONFUSION (model,gold):',dict(conf))
for g in ws[:6]:
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); m=pm(g['response'])
    print('WS %-9s %-8s M=%s G=%s'%(pr['family'],pr['view'][:8],(m or {}).get('status'),gold['status']))
    print('   M.facts:',json.dumps((m or {}).get('facts'),ensure_ascii=False)[:120])
    print('   G.facts:',json.dumps(gold.get('facts'),ensure_ascii=False)[:120])
```
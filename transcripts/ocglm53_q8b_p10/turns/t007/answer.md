Accuracy is only 15.8% — `wrong_answer` dominates (308/512). Let me examine what the model actually writes vs gold.```python
# Examine wrong_answer failures: model answer vs gold, and general output shape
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
n=0
for g in G:
    if 'wrong_answer' not in g['grade']['failures']: continue
    n+=1
    if n>14: break
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); m=pm(g['text'])
    print('FAM %-9s %s %s | M.status=%s G.status=%s'%(pr['family'],pr['view'][:6],pr['language'],(m or {}).get('status'),gold['status']))
    print('   M.ans:',json.dumps((m or {}).get('answer'),ensure_ascii=False)[:120])
    print('   G.ans:',json.dumps(gold['answer'],ensure_ascii=False)[:120])
```
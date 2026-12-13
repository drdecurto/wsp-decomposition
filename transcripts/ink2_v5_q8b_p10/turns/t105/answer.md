```python
# Inspect wrong_facts and wrong_status examples to characterize exact defects.
import json, collections, math
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
data={}
with open(prac) as f:
    for line in f:
        r=json.loads(line); data[r['id']]=r
rows=[json.loads(l) for l in open('gen_1.jsonl') if l.strip()]
for fail in ['wrong_facts','wrong_status','cut_at_max_tokens','invalid_json']:
    print('\n=====', fail)
    n=0
    for r in rows:
        if r['failure']!=fail: continue
        try:
            resp=json.loads(r['response']); gold=json.loads(data[r['id']]['gold_response'])
        except Exception:
            print(r['id'], 'unparsable', r['response'][:200]); n+=1; continue
        # summarize fact diffs
        diffs=[]
        rf, gf = resp.get('facts',{}), gold.get('facts',{})
        for k in sorted(set(rf)|set(gf)):
            if rf.get(k)!=gf.get(k): diffs.append((k, gf.get(k), rf.get(k)))
        print(r['id'], 'fam', r['family'], 'view', r['view'], 'lang', r['language'])
        print(' gold ans', gold.get('answer'), 'status', gold.get('status'))
        print(' resp ans', resp.get('answer'), 'status', resp.get('status'))
        print(' fact diffs (key, gold, resp):', diffs[:6])
        n+=1
        if n>=12: break
```


Decisive: on a **representative** held‑out set (sweep2), the mined direction is **neutral at a=1** (1 w2r, 1 r2w), and at higher strengths the math gain (wrong_answer↓) is offset by **format breakage + regressions** (r2w up to 9, invalid_json up to 37). So the mined direction alone is a weak/unreliable lever. I need a cleaner, more reliable lever. The other big category is **contract** (wrong_facts / wrong_status / format). Let me analyze those precisely (free) to find a targeted fixable pattern.

```python
import os, json, pickle
from collections import Counter, defaultdict
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
gold=pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
# use gen_1 (512 baseline) if available else gen_2_original
fn=WORK+"/gen_1.jsonl"
rows=[json.loads(l) for l in open(fn)]
print("gen_1 n=",len(rows), "fields:", sorted(rows[0].keys()))
def j(s):
    try: return json.loads(s)
    except: return None
# failure breakdown on 8 test views only
TESTV={'base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual'}
fb=Counter(); ntest=0
for r in rows:
    if r.get('view') in TESTV:
        ntest+=1; fb[r.get('failure')]+=1
print("test-view n=",ntest," failure:",dict(fb))
# wrong_facts categorization
def cat_facts(model, gref):
    mf=model.get('facts'); gf=gref.get('facts')
    if mf is None or gf is None: return 'facts-missing'
    if isinstance(mf,dict) and isinstance(gf,dict):
        if set(mf)==set(gf):
            vals=[ (k,str(mf[k]),str(gf[k])) for k in mf if str(mf[k])!=str(gf[k]) ]
            if not vals: return 'none'
            q=[ (a,b) for a,b in vals if b[1] in ('?','null',None) or b[2] in ('?','null',None)]
            return 'value-diff(%d)'%len(vals) if len(vals) else 'none'
        else:
            missing=set(gf)-set(mf); extra=set(mf)-set(gf)
            return 'keys-diff miss=%d extra=%d'%(len(missing),len(extra))
    return 'notdict'
wf=[r for r in rows if r.get('view') in TESTV and r.get('failure')=='wrong_facts']
print("\nwrong_facts n=",len(wf))
cc=Counter()
for r in wf:
    m=j(r.get('response','')); g=json.loads(gold[r['id']]['gold_response'])
    cc[cat_facts(m,g)]+=1
for k,v in cc.most_common(): print("   %-30s %d"%(k,v))
# show 4 examples
print("\n-- 4 wrong_facts (model vs gold facts) --")
for r in wf[:4]:
    m=j(r.get('response','')); g=json.loads(gold[r['id']]['gold_response'])
    print("  %s %s %s"%(r['family'],r['view'],r['language']))
    print("    MODEL facts:", json.dumps(m.get('facts'))[:140] if m else None)
    print("    GOLD  facts:", json.dumps(g.get('facts'))[:140])
```
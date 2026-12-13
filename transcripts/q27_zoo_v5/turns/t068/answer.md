

```python
# Examine concrete failing examples: status, facts, and answer (rational format) failures
import json, os, pickle, re
from collections import Counter, defaultdict
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
rows=[json.loads(l) for l in open(os.path.join(WORK,"gen_1.jsonl")) if l.strip()]
gold=pickle.load(open(os.path.join(WORK,"gold_by_id.pkl"),"rb"))
def gold_resp(rid): return gold[rid]['gold_response']
def jdump(x):
    try: return json.dumps(json.loads(x))
    except: return x

# 1) status failures
print("===== WRONG_STATUS examples =====")
for r in [r for r in rows if r['failure']=='wrong_status'][:4]:
    g=gold_resp(r['id'])
    print("view",r['view'],"lang",r['language'],"exp_status",g.get('status'))
    print("  MODEL:", (r['response'][:220]).replace('\n',' '))
    print("  GOLD :", json.dumps(g)[:220])
    print()

# 2) facts failures
print("===== WRONG_FACTS examples =====")
for r in [r for r in rows if r['failure']=='wrong_facts'][:5]:
    g=gold_resp(r['id'])
    print("view",r['view'],"lang",r['language'])
    print("  MODEL facts:", (jdump(r['response'])[:280]).replace('\n',' '))
    print("  GOLD  facts:", json.dumps(g.get('facts'))[:280])
    print()

# 3) answer rational-format failures (status solved, right-ish value)
print("===== WRONG_ANSWER sample (parse) =====")
wa=[r for r in rows if r['failure']=='wrong_answer']
cnt=0
for r in wa:
    g=gold_resp(r['id'])
    if g.get('status')!='solved': 
        print("  [expected status",g.get('status'),"] model:", r['response'][:150]); continue
    try:
        m=json.loads(r['response'])
    except:
        print("  [unparseable]", r['response'][:150]); continue
    a=m.get('answer') if isinstance(m,dict) else None
    if cnt<6:
        print("  view",r['view'],"lang",r['language'])
        print("   MODEL answer:", json.dumps(a)[:200])
        print("   GOLD  answer:", json.dumps(g.get('answer'))[:200])
        cnt+=1
```
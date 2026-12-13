

```python
# Fix gold parsing (values are python-repr strings) and show failing examples
import json, os, pickle, ast
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
rows=[json.loads(l) for l in open(os.path.join(WORK,"gen_1.jsonl")) if l.strip()]
gold=pickle.load(open(os.path.join(WORK,"gold_by_id.pkl"),"rb"))
def getd(rid):
    v=gold[rid]
    if isinstance(v,str):
        try: v=ast.literal_eval(v)
        except: v=None
    return v
def gold_resp(rid):
    d=getd(rid)
    g=d.get('gold_response') if d else None
    if isinstance(g,str):
        try: g=json.loads(g)
        except: g={'_raw':g}
    return g

print("===== WRONG_STATUS =====")
for r in [r for r in rows if r['failure']=='wrong_status'][:4]:
    g=gold_resp(r['id'])
    print("view",r['view'],"lang",r['language'],"exp_status",g.get('status') if isinstance(g,dict) else '?')
    print("  MODEL:", (r['response'][:220]).replace('\n',' '))
    print("  GOLD :", json.dumps(g)[:220])
    print()
print("===== WRONG_FACTS =====")
for r in [r for r in rows if r['failure']=='wrong_facts'][:5]:
    g=gold_resp(r['id'])
    print("view",r['view'],"lang",r['language'])
    print("  MODEL facts:", (r['response'][:260]).replace('\n',' '))
    print("  GOLD  facts:", json.dumps(g.get('facts') if isinstance(g,dict) else g)[:260])
    print()
print("===== WRONG_ANSWER (solved) parse =====")
wa=[r for r in rows if r['failure']=='wrong_answer']
cnt=0
for r in wa:
    g=gold_resp(r['id'])
    if not isinstance(g,dict) or g.get('status')!='solved':
        print("  [exp status", (g.get('status') if isinstance(g,dict) else '?'),"] model:", r['response'][:140]); continue
    try: m=json.loads(r['response'])
    except: print("  [unparseable]", r['response'][:140]); continue
    a=m.get('answer') if isinstance(m,dict) else None
    if cnt<6:
        print("  view",r['view'],"lang",r['language'])
        print("   MODEL answer:", json.dumps(a)[:180])
        print("   GOLD  answer:", json.dumps(g.get('answer'))[:180])
        cnt+=1
```
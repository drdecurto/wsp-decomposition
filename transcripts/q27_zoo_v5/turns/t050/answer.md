

The sweep shows a **real dose‑response**: w2r 3→3→10→11, r2w **0 at every strength**, wrong_answer 108→108→103→60→70 (math improves), but **invalid_json explodes** (2→1→7→41→24) at high strength. Net correct 11→11→18→19. Crucially, the direction never breaks a correct answer. The key question: are the a=3 `invalid_json` responses *correct math in broken format* (a format lever to unlock) or genuinely broken? Let me inspect.

```python
import os, json, pickle
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
gold=pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
S3={json.loads(l)['id']:json.loads(l) for l in open(WORK+"/gen_5_s3.jsonl")}
inv=[i for i in S3 if S3[i]['failure']=='invalid_json']
print("a=3 invalid_json n=",len(inv))
# classify: does the response, once cleaned, contain the right answer & parse?
import re
def try_parse(s):
    s=s.strip()
    if s.startswith('```'):
        s=re.sub(r'^```[a-zA-Z]*\n?','',s); s=re.sub(r'\n?```$','',s)
    try: return json.loads(s)
    except: return None
def close(g,m):
    try:
        from fractions import Fraction
        if isinstance(g,str) and isinstance(m,str):
            try: 
                if '/' in g and '/' in m: return Fraction(int(g.split('/')[0]),int(g.split('/')[1]))==Fraction(int(m.split('/')[0]),int(m.split('/')[1]))
            except: pass
        if isinstance(g,str) and isinstance(m,str):
            try: return abs(float(g)-float(m))<1e-6
            except: return g==m
        return g==m
    except: return False
n_valright=0
for i in inv[:10]:
    r=S3[i]['response']
    p=try_parse(r)
    g=json.loads(gold[i]['gold_response'])
    tag = "PARSE-OK-after-clean" if p is not None else "unparseable"
    # check if gold answer appears as substring
    has_ans = all(str(v) in r for v in (g.get('answer') or {}).values())
    print("---- %s %s %s :: %s  gold_ans=%s  gold_in_text=%s"%(i,S3[i]['family'],S3[i]['view'],tag,g.get('answer'),has_ans))
    print("   RESP:", r[:230].replace("\n","\\n"))
```
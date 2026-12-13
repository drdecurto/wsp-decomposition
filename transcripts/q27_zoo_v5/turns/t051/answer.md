

The triple-backtick literal in my source broke parsing. Let me use `chr(96)` to represent backticks.

```python
import os, json, pickle, re
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
gold=pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
S3={json.loads(l)['id']:json.loads(l) for l in open(WORK+"/gen_5_s3.jsonl")}
inv=[i for i in S3 if S3[i]['failure']=='invalid_json']
BT=chr(96)*3
def try_parse(s):
    s=s.strip()
    if s.startswith(BT):
        s=re.sub(r'^'+BT+r'[a-zA-Z]*\n?','',s); s=re.sub(r'\n?'+BT+r'$','',s).strip()
    try: return json.loads(s)
    except: return None
n_valright=0; n_fenced=0; n_other=0
for i in inv:
    r=S3[i]['response']
    if r.lstrip().startswith(BT): n_fenced+=1
    p=try_parse(r)
    if p is None: n_other+=1
    else:
        g=json.loads(gold[i]['gold_response'])
        ok = (p.get('status')==g.get('status')) and (p.get('answer')==g.get('answer'))
        if ok: n_valright+=1
print("a=3 invalid_json n=%d :: fenced=%d unparseable-after-clean=%d parse-but-wrong-or-missingkeys=%d"%(len(inv),n_fenced,n_other,len(inv)-n_fenced-n_other))
print("   of those that parse, correct answer & status:",n_valright)
print("\n--- 6 examples ---")
for i in inv[:6]:
    r=S3[i]['response']
    print("== %s %s %s =="%(i,S3[i]['family'],S3[i]['view']))
    print("  RESP:", r[:220].replace("\n","\\n"))
```
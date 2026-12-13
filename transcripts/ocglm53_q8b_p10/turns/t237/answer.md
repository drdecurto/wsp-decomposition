```python
# Deep-dive gen_1 failures: classify wrong_answer into format-vs-value, and boundary status/facts patterns; also read fwd_6 meta and items
import json, os, re, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
print('fwd_6 meta:', open(W+'/fwd_6/meta.json').read()[:800])
def parse_frac(s):
    s=str(s).strip()
    try:
        if '/' in s:
            a,b=s.split('/'); return Fraction(int(a),int(b))
        return Fraction(s)
    except Exception: return None
cnt=collections.Counter(); detail=collections.defaultdict(list)
for r in g1:
    gold=json.loads(prac[r['id']]['gold_response'])
    try: mres=json.loads(r['response'])
    except Exception: cnt['unparse']+=1; continue
    ok_status = mres.get('status')==gold['status']
    # facts comparison
    gf=gold['facts']; mf=mres.get('facts',{})
    facts_ok = set(gf)==set(mf) and all(parse_frac(mf[k])==parse_frac(v) if (parse_frac(mf[k]) is not None and parse_frac(v) is not None) else mf[k]==v for k,v in gf.items())
    ans_ok=False; fmt=None
    if gold['status']=='solved' and isinstance(mres.get('answer'),dict) and set(gold['answer'])==set(mres['answer']):
        vals=[]
        for k,v in gold['answer'].items():
            mv=mres['answer'][k]; gv=parse_frac(v); mp=parse_frac(mv)
            if mp is None: vals.append('nonnum'); fmt='nonnum'
            elif gv is not None and mp==gv:
                if str(mv).strip()==str(v).strip() or parse_frac(mv)==parse_frac(v): vals.append('equal')
            else: vals.append('ne'); fmt='ne'
        ans_ok = all(x=='equal' for x in vals) and len(vals)>0
        if not ans_ok and all(x=='equal' for x in vals)==False and any(parse_frac(mres['answer'][k]) is not None for k in gold['answer']):
            # check if numerically equal but string diff
            eq = all(parse_frac(mres['answer'][k])==parse_frac(v) for k,v in gold['answer'].items() if parse_frac(mres['answer'][k]) is not None)
            fmt = 'fmt_only' if eq else 'value_wrong'
    key=(r['view'], r['failure'])
    cnt[key]+=1
    if r['failure']=='wrong_answer': detail['wa_'+('fmt_only' if fmt=='fmt_only' else 'value')].append(r['id'])
    if r['view']=='boundary':
        # what facts did model give for missing
        missk=[k for k,v in gf.items() if v is None]
        if missk:
            mvv={k:mf.get(k,'ABSENT') for k in missk}
            cnt[('boundary_missingfact', tuple(sorted(str(v) for v in mvv.values())))]+=1
print()
print('failure x view:')
for k,v in sorted(cnt.items(), key=lambda x:-x[1])[:28]: print(' ',k,v)
print()
print('wrong_answer subtype: fmt_only',len(detail.get('wa_fmt_only',[])),'value',len(detail.get('wa_value',[])))
```
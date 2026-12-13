```python
# Reconstruct full failure anatomy from existing generation data (no forward passes): 
# (1) does the grader reject rationally-equal but differently-formatted answers? (2) wrong_answer subtypes;
# (3) does the explanation contain the gold value (copy opportunity)? (4) key order per variant (F2/B compliance);
# (5) needs-expected row classification; (6) token/cut stats.
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
print('gen_1 row fields:', list(g1[0].keys()))
print('gen_1: n=%d correct=%d'%(len(g1), sum(r['correct'] in (True,'True') for r in g1)))
print('failures:', collections.Counter(r['failure'] for r in g1).most_common())

def to_rat(v):
    try:
        s=str(v).strip().replace(' ','').replace(',','')
        if re.fullmatch(r'-?\d+',s): return Fraction(int(s))
        if re.fullmatch(r'-?\d+/\d+',s):
            n,d=s.split('/'); return Fraction(int(n),int(d))
        if re.fullmatch(r'-?\d*\.\d+',s): return Fraction(s)
        return None
    except Exception: return None

def key_order(resp):
    try: return tuple(json.loads(resp, object_pairs_hook=lambda x:x)[0][0] if False else list(json.loads(resp).keys()))
    except Exception:
        return tuple(re.findall(r'"([a-z_]+)"\s*:', resp)[:4])

def anat(rs,label,variant=None):
    out=collections.defaultdict(collections.Counter)
    for r in rs:
        v=variant(r) if variant else 'orig'
        es=r['expected_status']
        out[(v,es)]['n']+=1
        if r['correct'] in (True,'True'): out[(v,es)]['ok']+=1
        out[(v,es)][r['failure']]+=1
        out[(v,es)]['tok']+=r.get('completion_tokens',0)
        if r.get('cut_at_max_tokens') or r.get('cut'): out[(v,es)]['cut']+=1
        ko=key_order(r['response']); out[(v,es)]['ko:'+'>'.join(ko)]+=1
        gold=json.loads(byid[r['id']]['gold_response'])
        if es=='solved' and r['failure']=='wrong_answer':
            try: m=json.loads(r['response']); ma=m.get('answer')
            except Exception: out[(v,es)]['wa:unparse']+=1; continue
            if not isinstance(ma,dict) or not ma: out[(v,es)]['wa:notdict']+=1; continue
            gv=list(gold['answer'].values())[0]; mv=list(ma.values())[0]
            gr,mr=to_rat(gv),to_rat(mv)
            if gr is not None and mr is not None and gr==mr: out[(v,es)]['wa:rat_equal_str_diff']+=1
            else: out[(v,es)]['wa:value_diff']+=1
            ex=str(m.get('explanation',''))
            if str(gv) in ex: out[(v,es)]['expl_has_goldstr']+=1
            if mr is not None and str(mv) in ex: out[(v,es)]['expl_has_modelstr']+=1
        if es=='needs_clarification':
            try: m=json.loads(r['response'])
            except Exception: out[(v,es)]['nc:unparse']+=1; continue
            if m.get('status')!=es:
                out[(v,es)]['nc:status->'+str(m.get('status'))]+=1; continue
            if m.get('answer')!={}: out[(v,es)]['nc:ans_nonempty']+=1; continue
            gf,mf=gold['facts'],m.get('facts')
            if not isinstance(mf,dict) or set(gf)!=set(mf): out[(v,es)]['nc:factkeys']+=1; continue
            nd=[]; od=[]
            for k in gf:
                g,mm=gf[k],mf[k]
                if g is None and mm is None: continue
                if g is None: nd.append((k,mm))
                elif mm is None: od.append((k,'null'))
                elif str(g)!=str(mm): od.append((k,g,mm))
            if nd and not od: out[(v,es)]['nc:nullonly_' + ('qmark' if any(x[1] in ('?','"?"' ) for x in nd) else 'other')]+=1
            elif nd: out[(v,es)]['nc:null_and_other']+=1
            elif od: out[(v,es)]['nc:otherfacts']+=1
    return out
A1=anat(g1,'gen_1')
for k in sorted(A1, key=str): print(k, dict(A1[k]))
print()
print('sample gen_1 response (solved, wrong_answer):')
for r in g1:
    if r['expected_status']=='solved' and r['failure']=='wrong_answer':
        print('gold:', byid[r['id']]['gold_response'][:200]); print('model:', r['response'][:400]); break
```
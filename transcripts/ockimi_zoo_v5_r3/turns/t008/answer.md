```python
# Separate semantic arithmetic failures from exact-rational/schema failures and inspect stable update directions.
import sympy as sp

def rat_eq(a,b):
    try:
        if isinstance(a,bool) or isinstance(b,bool): return a==b
        return sp.Rational(str(a))==sp.Rational(str(b))
    except: return a==b

def obj_eq(a,b):
    if isinstance(a,dict) and isinstance(b,dict):
        return set(a)==set(b) and all(obj_eq(a[k],b[k]) for k in a)
    if isinstance(b,(int,float)) and not isinstance(b,bool):
        try:return rat_eq(a,b)
        except:return False
    if isinstance(a,(int,float)) and not isinstance(a,bool): return rat_eq(a,b)
    if b is None:return a is None or a=='?' # only for diagnostic alternate
    return rat_eq(a,b) if isinstance(a,(str,int,float)) and isinstance(b,str) else a==b
sem=collections.Counter(); byfam=collections.defaultdict(collections.Counter)
for g in basegen:
    r=byid[g['id']]
    try:p=json.loads(g['response'])
    except: sem['invalid']+=1;byfam[g['family']]['invalid']+=1;continue
    gold=json.loads(r['gold_response'])
    status=p.get('status')==gold['status']
    ans=obj_eq(p.get('answer'),gold['answer'])
    facts=obj_eq(p.get('facts'),gold['facts'])
    if g['correct']: cat='correct'
    elif status and ans and facts:cat='numeric_equal_but_exact_contract_fail'
    elif status and ans:cat='answer_equiv_facts_or_missing_null_wrong'
    elif status and facts:cat='facts_status_ok_answer_wrong'
    elif status:cat='status_ok_answer_facts_wrong'
    else:cat='status_wrong'
    sem[cat]+=1;byfam[g['family']][cat]+=1
print('semantic taxonomy',sem)
for f,c in byfam.items():print(f,c)
# Formatting of answer values among status/facts correct cases
fmt=collections.Counter()
for g in basegen:
    try:p=json.loads(g['response']);gold=json.loads(byid[g['id']]['gold_response'])
    except:continue
    if p.get('status')==gold['status'] and p.get('answer')!=gold['answer']:
        vals=list(p.get('answer',{}).values()) if isinstance(p.get('answer'),dict) else []
        if any(isinstance(x,float) for x in vals):fmt['float_json']+=1
        elif any(isinstance(x,int) for x in vals):fmt['int_json']+=1
        elif any(isinstance(x,str) and '.' in x for x in vals):fmt['decimal_string']+=1
        else:fmt['other_string_or_structure']+=1
print('wrong answer formatting (overlapping other failure possible)',fmt)
# Dominant singular direction concentration: is it a neuron-specific mechanism or a diffuse rotation?
for name in ['model.layers.17.mlp.down_proj.weight','model.layers.31.mlp.down_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.self_attn.o_proj.weight']:
    u,s,v,en=top_svd_factor('v2_mined',name,4)
    for side,x in [('left',u[:,0]),('right',v[:,0])]:
        xa=x.abs(); prob=(xa/xa.norm())**2
        print(name,side,'dim',len(x),'top1/4/16 mass',[round(float(xa.abs().topk(k).values.pow(2).sum()/xa.pow(2).sum()),3) for k in [1,4,16]],'effective_n',round(float(1/(prob**2).sum()),1))
```
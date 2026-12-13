```python
# Hypothesis: seed-shared low-rank updates are concentrated in a small set of layers/projections, and baseline wrong_answer includes both representation and genuine arithmetic failures.
from fractions import Fraction
import re, time

def rat(v):
    if v is None:return None
    if isinstance(v,bool):return None
    if isinstance(v,(int,float)):return Fraction(str(v))
    if isinstance(v,str):
        try:return Fraction(v)
        except:return None
    return None
sem=collections.Counter(); byfam=collections.defaultdict(collections.Counter)
for g in gen:
    if g['failure'] not in ('wrong_answer','wrong_facts'):continue
    r=byid[g['id']]
    try:p=json.loads(g['response']); gold=json.loads(r['gold_response'])
    except:continue
    if not isinstance(p,dict):continue
    # mathematical equality of answer values, independent of decimal/string representation
    pa=p.get('answer');ga=gold.get('answer')
    eqkeys=isinstance(pa,dict) and set(pa)==set(ga)
    eqvals=eqkeys and all((rat(pa[k]) is not None and rat(pa[k])==rat(ga[k])) or pa[k]==ga[k] for k in ga)
    exact_decimals=eqkeys and all(isinstance(pa[k],str) and '.' in pa[k] and rat(pa[k])==rat(ga[k]) for k in ga) if eqkeys else False
    key='math_equal' if eqvals else 'math_wrong'
    sem[key]+=1;byfam[r['family']][key]+=1
    if eqvals and g['failure']=='wrong_answer':sem['wrong_answer_but_math_equal']+=1
    if eqvals and len(sem) and len(examples['math_equal'])<5:examples['math_equal'].append((r['family'],pa,ga))
print('semantic answer analysis',sem,'by family',dict(byfam),'examples',examples['math_equal'][:3])
# Low-rank compact delta statistics.
def compact(adapter,name):
    B,A,s=adapter_factors(adapter,name)
    B=B.float();A=A.float()
    G=(A@A.T)*(B.T@B)
    return float(s*s*G.trace()), B,A,float(s)

def cossim(ad1,ad2,name):
    n1,B1,A1,s1=compact(ad1,name); n2,B2,A2,s2=compact(ad2,name)
    cross=(A1@A2.T)*(B2.T@B1)
    return float(s1*s2*cross.trace()/math.sqrt(n1*n2)), math.sqrt(n1),math.sqrt(n2)

t0=time.time(); normtab={}
for ad in ADAPTERS:
    rec=[]
    for name in adapter_tensors(ad):
        n,_,_,_=compact(ad,name)
        m=re.match(r'model\.layers\.(\d+)\.(.*)\.weight',name)
        rec.append((name,int(m.group(1)),m.group(2),math.sqrt(n)))
    normtab[ad]=rec
print('seconds',time.time()-t0)
for ad in ADAPTERS:
    rec=normtab[ad]
    print(ad,'total_norm',round(math.sqrt(sum(x[3]**2 for x in rec)),2),'top',[(x[1],x[2],round(x[3],3)) for x in sorted(rec,key=lambda x:-x[3])[:6]])
# Layer totals, averaged across seed triplets
for recipe,ads in [('v2mined',['v2_mined','v2_mined_s1','v2_mined_s2']),('v2rand',['v2_random','v2_random_s1','v2_random_s2']),('v4',['v4c_8b_s1','v4c_8b_s2','b_s3'])]:
    lay=np.array([[sum(x[3]**2 for x in normtab[ad] if x[1]==l) for l in range(36)] for ad in ads])
    score=np.sqrt(lay.mean(0))
    print('\n',recipe,'layer RMS delta norm',np.round(score,2).tolist())
    print('top layers',sorted(enumerate(score),key=lambda x:-x[1])[:12])
    proj={p:np.mean([[x[3] for x in normtab[ad] if x[2]==p] for ad in ads]) for p in sorted(set(x[2] for x in normtab[ads[0]]))}
    print('proj mean norms',{k:round(v,3) for k,v in proj.items()})
# cache summaries
import pickle
pickle.dump(normtab,open(WORK+'/normtab.pkl','wb'))
```
```python
# Estimate the repairable headroom and compute the correct token direction for the model's actual pretty-JSON placeholder.
from fractions import Fraction
def normval(v):
    if isinstance(v,str):
        try:return Fraction(v)
        except:return v
    if isinstance(v,(int,float)):return Fraction(str(v))
    return v
def semeq(a,b):
    if isinstance(a,dict) and isinstance(b,dict):return set(a)==set(b) and all(semeq(a[k],b[k]) for k in a)
    return normval(a)==normval(b)
def repair_null(r):
    try:o=json.loads(r['response']);g=json.loads(P[r['id']]['gold_response'])
    except:return False
    if set(o)!=set(g) or not isinstance(o.get('facts'),dict):return False
    for k,v in list(o['facts'].items()):
        if v=='?' and g.get('facts',{}).get(k) is None:o['facts'][k]=None
    return semeq(o,g)
for label,R in [('diag',B),('null8',base8.values())]:
    R=list(R); pot=[r for r in R if not r['correct'] and repair_null(r)]
    print(label,'n',len(R),'correct',sum(r['correct'] for r in R),'null repairable',len(pot),Counter((r['family'],r['language']) for r in pot))
    print('repairable ids',json.dumps([r['id'] for r in pot])[:500])
# all actual-placeholder rows with otherwise gold status
for label,R in [('diag',B),('null8',list(base8.values()))]:
    sel=[]
    for r in R:
        try:o=json.loads(r['response']);g=json.loads(P[r['id']]['gold_response'])
        except:continue
        if o.get('status')=='needs_clarification' and g.get('status')=='needs_clarification' and any(v=='?' and g['facts'].get(k) is None for k,v in o.get('facts',{}).items()):sel.append(r)
    print(label,'needs clarification placeholders',len(sel),'currently correct',sum(r['correct'] for r in sel),'repairable',sum(repair_null(r) for r in sel))
# actual competitor ids and raw D32 alignment
pairs=[(845,27244),(2921,27244),(845,330),(2921,82729),(2921,30)]
for a,b in pairs:
    d=Uo[a]-Uo[b]
    print('pair',a,b,repr(tok.decode([a])),repr(tok.decode([b])),'Ddot',float(D32@d),'norm',float(d.norm()),'cos',float(D32@d/(D32.norm()*d.norm())))
for i,q in [(0,238),(3,293),(1,245),(2,251),(4,291),(5,326)]:
    h36=torch.tensor(H36_7[i,q]).float(); rms=h36.norm()/np.sqrt(4096)
    hn=nf*h36/rms; lg=Uo@hn
    print('site',i,q,'h36norm',round(float(h36.norm()),2),'rms',round(float(rms),3),'act',round(float(A7[i,q,9840]),2),'margins 845-27244',round(float(lg[845]-lg[27244]),3),'2921-27244',round(float(lg[2921]-lg[27244]),3),'845-330',round(float(lg[845]-lg[330]),3))
```
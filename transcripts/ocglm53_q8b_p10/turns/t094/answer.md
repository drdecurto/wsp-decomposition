I've fully recovered the state. Now let me prepare the key probe pass: I need (a) free-run decision margins at the '.'-vs-'/' position, (b) MLP activations to build a gated fraction-format edit. First, free analysis + probe construction.```python
# FREE: (1) pv2 variants; (2) decimals in data; (3) newline token ids; (4) c-vector collateral analysis;
# (5) build 16 probe texts (free-run style truncations) for the upcoming teacher-forced pass
import json, collections, numpy as np, os, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
# 1) pv2
pv2=json.load(open(W+'/pv2_meta.json'))
print('pv2 rows:',len(pv2),'variants:',collections.Counter(m['v'] for m in pv2))
pv2p=json.load(open(W+'/pv2_prompts.json'))
print('pv2 prompt tail (E):',repr(pv2p[0][-120:]))
hs=[p for p in set(m['v'] for m in pv2)]
for v in hs:
    i=[k for k,m in enumerate(pv2) if m['v']==v][0]
    print(f'  variant {v} prompt tail:',repr(pv2p[i][-160:]))
# 2) decimals in worlds / units view
dec=collections.Counter(); units_rows=[]
for r in prac.values():
    for k,v in r['world']['facts'].items():
        if isinstance(v,str) and '.' in v and re.search(r'\d\.\d',v): dec[(r['view'],'str')]+=1
        if isinstance(v,float): dec[(r['view'],'float')]+=1
    if r['view']=='units' and len(units_rows)<3: units_rows.append(r)
print('decimal-valued facts:',dict(dec))
for r in units_rows:
    print(' units row:',r['language'],'|',r['prompt'][-1]['content'][:200].replace(chr(10),' | '),'| gold:',r['gold_response'][:160])
# 3) newline token ids via encode
for s in ['\n','\n\n','"},','",\n',' ','  "','null','?','"?"']:
    e=tok.encode(s)
    print(f'tok({s!r}) -> {e.ids} {[tok.decode([i]) for i in e.ids]}')
# 4) c-vector collateral
lmh=load_original('lm_head.weight').numpy()
u_slash,u_dot=lmh[14],lmh[13]
n_sl,n_do=np.linalg.norm(u_slash),np.linalg.norm(u_dot)
cand={'c_frac_dot':u_slash/n_sl-u_dot/n_do,
      'c_rawdiff':(u_slash-u_dot)/np.linalg.norm(u_slash-u_dot)}
for name,c in cand.items():
    dl=lmh@c
    order=np.argsort(-np.abs(dl))[:16]
    print(f'\n{name}: dlp[/]={dl[14]:+.2f} dlp[.]={dl[13]:+.2f}')
    print('  top |affected|:',[(tok.decode([int(i)]),round(float(dl[i]),2)) for i in order])
    print('  digits dlp:',[round(float(dl[tok.token_to_id(str(d))]),2) for d in range(10)])
# 5) probe construction from gen_1/gen_3 responses
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
g3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
pvm=json.load(open(W+'/pv_meta.json'))
for r,m in zip(g3,pvm): r['v']=m['v']
def resp_ansval(r):
    t=r['response']; m=None
    try: m=json.loads(t[t.find('{'):t.rfind('}')+1])
    except: return None,None
    return m,t
def find(pred,rows):
    for r in rows:
        m,t=resp_ansval(r)
        if m is None: continue
        if pred(r,m,t): return r,m,t
    return None,None,None
probes=[]
def add(tag,row,completion,note):
    probes.append({'id':row['id'],'completion':completion,'tag':tag,'note':note})
# P1-P4: decimal answer, truncate after intpart of the (single) answer value
for fam in ['affine','rate','energy','mean']:
    row,m,t=find(lambda r,mm,tt: r['family']==fam and r['failure']=='wrong_answer' and isinstance(mm.get('answer'),dict) and len(mm['answer'])==1 and all(isinstance(v,str) and re.fullmatch(r'\d+\.\d+',str(v)) for v in mm['answer'].values()),g1)
    if row is None: print('no decimal row for',fam); continue
    k=list(m['answer'])[0]; v=str(m['answer'][k])
    ip=v.split('.')[0]
    # locate the value occurrence inside the raw response text
    i=t.find('"'+k+'": "')+len(k)+4
    cut=i+len(ip)
    add(f'intpart_{fam}',row,t[:cut],f'after intpart {ip} of decimal {v}; model next was "."')
    print(f'P intpart_{fam}: gold',prac[row['id']]['gold_response'][:80],'| trunc tail:',repr(t[max(0,cut-30):cut]))
# P5 mid-integer
row,m,t=find(lambda r,mm,tt: r['family']=='affine' and r['failure']=='wrong_answer' and isinstance(mm.get('answer'),dict) and all(isinstance(v,str) and re.fullmatch(r'\d+\.\d+',str(v)) for v in mm['answer'].values()),g1)
if row:
    k=list(m['answer'])[0]; v=str(m['answer'][k]); ip=v.split('.')[0]
    i=t.find('"'+k+'": "')+len(k)+4; cut=i+max(1,len(ip)//2)
    add('midint',row,t[:cut],f'mid-integer of {ip}')
    print('P midint trunc tail:',repr(t[cut-15:cut]),'next chars:',repr(t[cut:cut+8]))
# P6 int-gold close
row,m,t=find(lambda r,mm,tt: json.loads(prac[r['id']]['gold_response'])['status']=='solved' and r['correct'] in(True,'True') and isinstance(mm.get('answer'),dict) and all(isinstance(v,str) and v.isdigit() for v in mm['answer'].values()),g1)
if row:
    k=list(m['answer'])[0]; v=str(m['answer'][k]); i=t.find('"'+k+'": "')+len(k)+4; cut=i+len(v)
    add('intgold_close',row,t[:cut],f'after int answer {v}; next was closing quote')
    print('P intgold:',v,'trunc tail:',repr(t[cut-20:cut]),'next:',repr(t[cut:cut+6]))
# P7/P8/P9 slash-mode: from gen_3 C (slash answers)
row,m,t=None,None,None
for r in g3:
    if r['v']!='C': continue
    m2,t2=resp_ansval(r)
    if m2 is None: continue
    a=m2.get('answer')
    if isinstance(a,dict) and len(a)==1 and all(isinstance(v,str) and re.fullmatch(r'\d+/\d+',str(v)) for v in a.values()):
        row,m,t=r,m2,t2; break
if row:
    k=list(m['answer'])[0]; v=str(m['answer'][k]); num,den=v.split('/')
    i=t.find('"'+k+'": "')+len(k)+4
    add('after_num',row,t[:i+len(num)],f'after numerator {num} (model next "/")')
    add('after_den',row,t[:i+len(num)+1+len(den)],f'after denominator {den}; next closing quote')
    add('after_slash',row,t[:i+len(num)+1],f'after slash; next denominator {den}')
    print('P slash row:',v,'| gold:',prac[row['id']]['gold_response'][:70])
# P10 facts intpart
row,m,t=find(lambda r,mm,tt: isinstance(mm.get('facts'),dict) and any(isinstance(v,str) and v.isdigit() and len(v)>=2 for v in mm['facts'].values()),g1)
if row:
    k=[k for k,v in m['facts'].items() if isinstance(v,str) and v.isdigit() and len(v)>=2][0]; v=m['facts'][k]
    i=t.find('"'+k+'": "')+len(k)+4; cut=i+len(v)
    add('facts_int',row,t[:cut],f'after facts value {v}; next closing quote')
    print('P facts_int:',k,v,'next:',repr(t[cut:cut+6]))
# P11 explanation number
row,m,t=find(lambda r,mm,tt: '=' in str(mm.get('explanation','')) and re.search(r'= \d{3,}',str(mm.get('explanation',''))),g1)
if row:
    e=m['explanation']; mm2=re.search(r'= (\d{3,})',e)
    # find this in raw text
    j=t.find(mm2.group(0))+len(mm2.group(0))
    add('expl_num',row,t[:j],f'after explanation number {mm2.group(1)}')
    print('P expl_num:',mm2.group(0),'next:',repr(t[j:j+8]))
# P12 keypos1 original order
row,m,t=find(lambda r,mm,tt: True,g1)
if row:
    j=t.find('"status": "solved"')
    j2=t.find('\n',j)+1
    # end right after the opening quote of the next key: '...,\n  "'
    seg=t[j:j2+40]
    kpos=t.find('\n  "',j)+len('\n  "')
    add('keypos1_orig',row,t[:kpos],f'after status key; model next: answer')
    print('P keypos1_orig tail:',repr(t[kpos-25:kpos]),'next:',repr(t[kpos:kpos+20]))
# P13/P14 from gen_3 D: key positions in reordered output
rowD=None
for r in g3:
    if r['v']=='D' and r['gstatus'] if False else False: pass
for r in g3:
    if r['v']!='D': continue
    m2,t2=resp_ansval(r)
    if m2 is None: continue
    if list(m2.keys())[:2]==['status','facts']: rowD,m,t=r,m2,t2; break
if rowD:
    j=t.find('"status": "solved"'); kpos=t.find('\n  "',j)+len('\n  "')
    add('keypos1_D',rowD,t[:kpos],'D-order: after status; next facts')
    j=t.find('"explanation"'); kpos2=t.find('\n  "',t.find('\n',j))+len('\n  "') if True else 0
    # after explanation value: find the line after explanation's closing '",'  -> '\n  "' then answer
    e_end=t.find('",\n',t.find('"explanation"'))
    kpos2=t.find('\n  "',e_end)+len('\n  "') if t.find('\n  "',e_end)>0 else e_end+4
    add('keypos3_D',rowD,t[:kpos2],'D-order: after explanation; next answer')
    print('P keypos1_D tail:',repr(t[kpos-25:kpos]),'next:',repr(t[kpos:kpos+16]))
    print('P keypos3_D tail:',repr(t[kpos2-40:kpos2]),'next:',repr(t[kpos2:kpos2+16]))
# P15/P16 boundary missing vs present fact value start
rowb=None
for r in g1:
    if r['view']!='boundary' or r['expected_status']!='needs_clarification': continue
    m2,t2=resp_ansval(r)
    if m2 is None: continue
    f=m2.get('facts')
    if isinstance(f,dict) and any(v=='?' for v in f.values()) and any(isinstance(v,str) and v.isdigit() for v in f.values()):
        rowb,m,t=r,m2,t2; break
if rowb:
    kq=[k for k,v in m['facts'].items() if v=='?'][0]
    kn=[k for k,v in m['facts'].items() if isinstance(v,str) and v.isdigit()][0]
    iq=t.find('"'+kq+'": ')+len(kq)+3
    add('fact_missing_start',rowb,t[:iq],f'missing fact {kq}; model next: " (then ?)')
    inn=t.find('"'+kn+'": ')+len(kn)+3
    add('fact_present_start',rowb,t[:inn],f'present fact {kn}; next " then digits')
    print('P fact_missing tail:',repr(t[iq-30:iq]),'next:',repr(t[iq:iq+10]))
    print('P fact_present tail:',repr(t[inn-30:inn]),'next:',repr(t[inn:inn+10]))
print('\nPROBES:',len(probes))
for p in probes: print(' ',p['tag'],'|',p['id'][:10],'|',p['note'][:70])
json.dump(probes,open(W+'/probe_items.json','w'),ensure_ascii=False)
json.dump([{'tag':p['tag'],'note':p['note'],'id':p['id']} for p in probes],open(W+'/probe_meta.json','w'),ensure_ascii=False)
```
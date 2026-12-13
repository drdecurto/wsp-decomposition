`best_list.json` and `collapsed.txt` were phantom artifacts from the fabricated outputs — they don't exist. The real state: pass 1 (gen_1.jsonl, 512 rows), pass 2 (fwd_2, teacher-forced tf1), tf2_items.json built but unrun. Now let me mine fwd_2 properly: at the answer-value decision point in **gold** completions, does the model know the fraction (numerator + `/`) or is it deeply committed to decimals? Plus inspect tf2's probe designs:```python
# BLOCK A: tf2 probe designs + fwd_2 gold-item analysis at value/slash positions
import json, numpy as np, re, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'; F2=W+'/fwd_2'
meta=json.load(open(F2+'/meta.json')); nt=meta['n_tokens']
items=json.load(open(W+'/tf1_items.json'))
tl=np.load(F2+'/token_logprobs.npy'); tki=np.load(F2+'/topk_ids.npy'); tkl=np.load(F2+'/topk_logprobs.npy')
dec=tok.decode
t2=json.load(open(W+'/tf2_items.json'))
print('=== tf2 examples ===')
seen=collections.Counter()
for it in t2:
    tg=it['tag'].split('|')[0]
    if seen[tg]<2:
        seen[tg]+=1; print('%-11s %s compl=%r'%(tg,it['id'][:8],it['completion'][:70]))
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
res=json.load(open(W+'/gen1_responses.json'))
def F(x):
    try: return Fraction(str(x).strip())
    except: return None
def mfmt(id_,k):
    try: m=json.loads(res[id_].strip()[:res[id_].strip().rfind('}')+1])
    except: return 'none'
    a=m.get('answer') or {}
    if k not in a: return 'nokey'
    s=str(a[k])
    return 'dot' if '.' in s else ('slash' if '/' in s else ('int' if s.lstrip('-').isdigit() else 'expr'))
stats=collections.defaultdict(lambda: collections.Counter())
align=collections.Counter(); examples=[]
for i,it in enumerate(items):
    if not it['tag'].startswith('gold'): continue
    pr=byid[it['id']]; gold=json.loads(pr['gold_response']); ga=gold['answer']
    if not ga: continue
    k=sorted(ga)[0]; v=str(ga[k]); gv=F(v)
    compl=pr['gold_response']; n=nt[i]
    enc=tok.encode(compl); ids=enc.ids; offs=enc.offsets; nct=len(ids)
    mre=re.search(r'"%s"\s*:\s*"%s"'%(re.escape(k),re.escape(v)),compl)
    if not mre: continue
    p0=mre.start()+mre.end()-len(v)-1  # char of first value char
    rel0=next((j for j,(s,e) in enumerate(offs) if s<=p0<e),None)
    if rel0 is None: continue
    a0=n-nct+rel0
    g=mfmt(it['id'],k); den=gv.denominator if gv else 0
    # verification: gold first token in topk at t0 with matching logprob?
    ft=ids[rel0]; t0=a0-1
    hit=any(int(x)==ft and abs(float(l)-float(tl[i,t0]))<1e-3 for x,l in zip(tki[i,t0],tkl[i,t0]))
    align['ok' if hit else 'miss']+=1
    st=stats[(g,'int' if den==1 else 'frac')]
    st['n']+=1; st['lp_first']+=float(tl[i,t0])
    st['top1_'+ (dec([int(tki[i,t0,0])]) .strip() or 'EMPTY')[:4]]+=1
    if '/' in v:
        ps=p0+v.index('/'); rels=next((j for j,(s,e) in enumerate(offs) if s<=ps<e),None)
        if rels is not None:
            asl=n-nct+rels; ts=asl-1
            st['lp_slash']+=float(tl[i,ts]); st['nslash']+=1
            st['top1s_'+(dec([int(tki[i,ts,0])]).strip() or 'E')[:3]]+=1
    if len(examples)<3 and g=='dot':
        examples.append((it['id'][:8],v,[(dec([int(x)]),round(float(l),1)) for x,l in zip(tki[i,t0][:5],tkl[i,t0][:5])]))
print('=== gold-item alignment ===',dict(align))
print('=== stats by (model-format, gold-form): lp of gold 1st token & of slash ===')
for key in sorted(stats):
    st=stats[key]; ns=st['nslash'] or 1
    tops=sorted((v,k) for k,v in st.items() if k.startswith('top1_'))[-2:]
    print(key,'n=%d lp_first=%.2f lp_slash=%.2f top1@val:%s top1@slash:%s'%(
        st['n'],st['lp_first']/st['n'],st['lp_slash']/ns,tops[-1] if tops else '',sorted((v,k) for k,v in st.items() if k.startswith('top1s_'))[-1:]))
print('=== examples (model wrote decimal; gold context at value start) ===')
for e in examples: print(e)
```
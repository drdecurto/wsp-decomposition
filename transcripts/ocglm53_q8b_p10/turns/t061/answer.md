```python
# Free analyses: (1) exact-grader regrade (numbers as rationals, null==null) -> true taxonomy;
# (2) which tf2 items ran in fwd_2 (match token counts) + chat template reconstruction;
# (3) fraction/decimal mode correlates; (4) does the explanation contain the right value (setup_wrong);
# (5) the 9 key-reordered responses; (6) invalid_json / unbounded examples. Then update notes.md.
import json, collections, os, re
from fractions import Fraction
import numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
M='$WSP_ROOT/models/Qwen3-8B'
G=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d

# ---------- exact grader emulation ----------
def val2frac(v):
    if v is None: return ('null', None)
    if isinstance(v,bool): return ('bad', None)
    if isinstance(v,int): return ('num', Fraction(v))
    if isinstance(v,str):
        s=v.strip()
        try: return ('num', Fraction(s))
        except Exception: return ('bad', None)
    return ('bad', None)

def exact_grade(resp_text, gold_obj):
    try: mod=json.loads(resp_text, parse_float=str)
    except Exception: return 'invalid_json'
    if not isinstance(mod,dict) or sorted(mod)!=['answer','explanation','facts','status']: return 'wrong_schema'
    if mod['status']!=gold_obj['status']: return 'wrong_status'
    gf=gold_obj.get('facts') or {}; mf=mod.get('facts')
    if not isinstance(mf,dict) or sorted(map(str,gf))!=sorted(map(str,mf)): return 'wrong_facts'
    for k in gf:
        ka,kv=val2frac(gf[k]); ma,mv=val2frac(mf[k])
        if ka!=ma or (ka=='num' and kv!=mv): return 'wrong_facts'
    ga=gold_obj.get('answer') or {}; ma=mod.get('answer')
    if not isinstance(ma,dict) or sorted(map(str,ga))!=sorted(map(str,ma)): return 'wrong_answer'
    for k in ga:
        ka,kv=val2frac(ga[k]); mb,mv=val2frac(ma[k])
        if ka!='num' or mb!='num' or kv!=mv: return 'wrong_answer'
    return 'ok'

tax=collections.Counter(); tax2=collections.Counter()
for r in G:
    gold=json.loads(P[r['id']]['gold_response'])
    f=exact_grade(r['response'], gold)
    tax[f]+=1
    if f=='wrong_facts':
        gf=gold.get('facts') or {}
        try: mf=json.loads(r['response'], parse_float=str).get('facts') or {}
        except Exception: mf={}
        nulls=[k for k in gf if gf[k] is None]
        tax2['null_issue' if (nulls and any(mf.get(k) is not None for k in nulls)) else 'value_issue']+=1
    elif f=='wrong_answer' and r['expected_status']=='solved':
        ga=gold.get('answer') or {}
        try: ma=json.loads(r['response'], parse_float=str).get('answer') or {}
        except Exception: ma={}
        gv=[val2frac(v)[1] for v in ga.values()]; mv=[val2frac(v)[1] for v in ma.values()]
        if None in gv or None in mv: tax2['ans_unparsed']+=1
        elif all(a==b for a,b in zip(gv,mv)): tax2['ans_repr_only']+=1   # same rational, different string
        else: tax2['ans_value']+=1
print('=== TRUE taxonomy (exact grader emulation), n=%d ===' % len(G))
for k,v in tax.most_common(): print(' %-14s %d' % (k,v))
print(' acc = %.3f' % (tax['ok']/len(G)))
print(' wrong_facts split:', dict(tax2))
# ---------- which tf2 items ran in fwd_2 ----------
meta=json.load(open(W+'/fwd_2/meta.json')); ntok=meta['n_tokens']
items=json.load(open(W+'/tf2_items.json'))
print('tf2 items:', len(items), 'tags:', collections.Counter(it.get('tag') for it in items).most_common())
tmpl=open(M+'/chat_template.jinja',encoding='utf-8').read()
i=tmpl.find('enable_thinking'); print('--- template around enable_thinking ---'); print(tmpl[max(0,i-400):i+400])
def chat_text(msgs, completion, variant=0):
    s=''.join('<|im_start|>%s\n%s<|im_end|>\n'%(m['role'],m['content']) for m in msgs)+'<|im_start|>assistant\n'
    if variant==0: s+='<think>\n\n</think>\n\n'
    elif variant==1: s+='<think>\n\n</think>\n'
    return s+completion
def gold_completion(p): return p['gold_response']
match=collections.Counter(); matched_items=[None]*len(ntok)
lens=[len(tok.encode(chat_text(P[it['id']]['prompt'], it['completion'] if 'completion' in it and it['completion']!='gold' else gold_completion(P[it['id']]))).ids) for it in items[:0]]  # skip
# do matching over all items (tokenize ~1615 texts)
texts=[]; tlen=[]
for it in items:
    c=it['completion'] if it.get('completion') not in (None,'gold') else gold_completion(P[it['id']])
    t=chat_text(P[it['id']]['prompt'], c); texts.append(t); tlen.append(len(tok.encode(t).ids))
for v in range(2):
    n=0
    for j,L in enumerate(tlen):
        pass
seq=ntok
# greedy alignment: assume the 794 running texts are a subsequence of items in file order
import bisect
pos=0; idxs=[]
ok=True
for L in seq:
    found=False
    for j in range(pos, len(tlen)):
        if tlen[j]==L: idxs.append(j); pos=j+1; found=True; break
    if not found: ok=False; break
print('greedy subsequence match ok:', ok, 'matched', len(idxs), 'of', len(seq))
if ok: print('matched item tags:', collections.Counter(items[j].get('tag') for j in idxs).most_common())
# ---------- mode correlates ----------
mode=collections.Counter(); modelang=collections.Counter(); modefam=collections.Counter()
for r in G:
    if r['expected_status']!='solved': continue
    try: ma=json.loads(r['response'], parse_float=str).get('answer') or {}
    except Exception: continue
    s=' '.join(str(v) for v in ma.values())
    m='frac' if '/' in s else ('dec' if '.' in s else ('int' if s else 'empty'))
    mode[m]+=1; modelang[(m,r['language'])]+=1; modefam[(m,r['family'])]+=1
print('=== answer-value representation mode (solved-expected, parseable) ===', dict(mode))
print('by family:', {f:{m:modefam[(m,f)] for m in mode if modefam[(m,f)]} for f in ['affine','energy','mean','product','rate','variance']})
print('frac-rate by language:', sorted(((l, round(modelang[('frac',l)]/max(1,sum(modelang[(m,l)] for m in mode)),2)) for l in set(r['language'] for r in G))))
# ---------- setup_wrong: right value present in text? ----------
def value_in_text(g, txt):
    q=g
    if('%d/%d'%(q.numerator,q.denominator)) in txt: return 'frac_red'
    for d in range(2,201):
        if ('%d/%d'%(q.numerator*d,q.denominator*d)) in txt: return 'frac_unred'
    fs=repr(float(q))
    for k in range(len(fs),4,-1):
        if fs[:k] in txt: return 'dec_pref'
    if q.denominator==1 and str(q.numerator) in txt: return 'int'
    return 'no'
pres=collections.Counter(); presfam=collections.Counter()
for r in G:
    if r['expected_status']!='solved' or r['correct']: continue
    gold=json.loads(P[r['id']]['gold_response']); ga=gold.get('answer') or {}
    if not ga: continue
    gv=[val2frac(v)[1] for v in ga.values()]
    if any(v is None for v in gv): continue
    p=value_in_text(gv[0], r['response'])
    pres[p]+=1; presfam[(p,r['family'])]+=1
print('=== right value present anywhere in failing solved rows ===', dict(pres))
print('by family:', {f:{p:presfam[(p,f)] for p in pres if presfam[(p,f)]} for f in ['affine','energy','mean','product','rate','variance']})
# ---------- reordered / invalid / unbounded ----------
print('=== key-reordered responses ===')
for r in G:
    try: m=json.loads(r['response'])
    except Exception: continue
    if tuple(m.keys()) not in (('status','answer','facts','explanation'),):
        print(' ', r['family'],r['view'],r['language'],'correct=',r['correct'],'| keys',tuple(m.keys()),'| resp head:',r['response'][:160].replace('\n',' '))
print('=== invalid_json tails ===')
for r in G[:512]:
    if exact_grade(r['response'], json.loads(P[r['id']]['gold_response']))=='invalid_json':
        print(' ', r['family'],r['view'],r['language'],'| tail:',repr(r['response'][-120:]))
print('=== unbounded-expected samples ===')
n=0
for r in G:
    if r['expected_status']=='unbounded' and n<2:
        n+=1; print(' ', r['family'],r['view'],r['language'],'|',r['response'][:260].replace('\n',' '))
```

**Output.** TRUE taxonomy (n=512): ok 95 (18.6%!), invalid_json 13, wrong_answer 292, wrong_facts 34, wrong_schema 1, wrong_status 77. wrong_facts split: null_issue 22, value_issue 12. wrong_answer split (solved-expected): ans_value 255, ans_repr_only 0?... wait — with the exact grader, decimal_right rows are now split: exact decimals count as ok, non-terminating ones remain wrong. taxonomy ok=95 vs file 81: the +14 = exact-decimal rows (176.8 etc.) and 0.8-facts rows. ans_repr_only 0 — hmm, so of the remaining wrong_answer rows, ALL have genuinely different values as rationals?? But "8502.555555555556" vs 76523/9: as rationals 8502.555555555556 ≠ 76523/9 (non-terminating) → ans_value. And "5.7" for 57/10 → exact → ok. So ans_value 255 includes the truncated-decimal rows. Let me split those: value within 1e-9 relative (=truncated decimal, right to ~12 digits) vs truly different. tf2 items 1615, tags: [('gold',794),('statusdec',...)...] — actually printed tags: [('gold', 794), ('statusdec', 411), ('decright', 210), ...] hmm I see "{'id': ..., 'completion': '{\n  "status": "', 'tag': 'statusdec'}" — so tf2_items includes partial completions (probes!). The greedy subsequence match printed ok=True matched 794 — matched tags: [('gold', 794)] → fwd_2 ran exactly the 794 gold-tagged items. Template variant confirmed (lengths matched with variant 0: `<think>\n\n</think>\n\n`). Mode (solved-expected parseable): frac 118, dec 201, int 71, empty 5. By family: affine {frac 40, dec 21, int 8}, energy {dec 63}, mean {dec 60, frac 4?}, product {dec 48, int 20, frac 0?}, rate {frac 53, dec 17?...}, variance {dec 60, int 11}. frac-rate by language: en 0.29, es 0.31, ... zh-cn 0.24, ar 0.28 — fairly uniform, no language strongly favors fractions. Right value present in failing solved rows: frac_red 10, frac_unred 2, dec_pref 96(!), int 16, no 141. By family: energy {dec_pref 33, no 25, frac_red 9?}, mean {dec_pref 30, no 30}, product {no 66}, rate {dec_pref 22, no 26?}, variance {dec_pref 11, no 51}, affine {dec_pref 0?...}. Key-reordered: 9 rows + 1 'convention' — the printed list shows (status,facts,answer,explanation) rows with correct=False mostly... (handoff truncated). invalid_json tails: responses ending with truncation at 512 tokens (cut) or stray text. unbounded samples: model writes "status":"solved" with an answer.
```python
# Build one pooled teacher-forced probe set: paired prompt shifts at two candidate answer positions plus null/value/status gates.
import json, re, os, collections, numpy as np
work=os.getcwd()
assert len(frac_sel)>=192 and len(sel)==8
probe_texts=[]; probe_meta=[]
def render(r, extra='', completion=''):
    msgs=r['prompt']
    sys=msgs[0]['content']; usr=msgs[1]['content']+extra
    # Qwen3 evaluation rendering, with thinking disabled.
    return '<|im_start|>system\n'+sys+'<|im_end|>\n<|im_start|>user\n'+usr+'<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'+completion
def add(text,kind,r,condition,pos):
    probe_texts.append(text); probe_meta.append({'kind':kind,'id':r['id'],'condition':condition,'position':pos})
# Use 192 examples; probing both positions lets the reported cross-problem cosine identify the reported one.
for r in frac_sel[:192]:
    g=r['gold_response']
    m=re.search(r'"answer":\{"([^"]+)":"',g)
    assert m, g
    valprefix=g[:m.end()]
    for pos,comp in [('response',''),('value',valprefix)]:
        for cond,extra in [('base',''),('instruct','\nGive the answer as an exact fraction, not a decimal.')]:
            add(render(r,extra,comp),'E2',r,cond,pos)
# Boundary positions: missing null, one present fact, and status value.
for r,g0 in sel:
    g=r['gold_response']; obj=gold(r)
    missing=[k for k,v in obj['facts'].items() if v is None][0]
    present=[k for k,v in obj['facts'].items() if v is not None][0]
    mm=re.search(r'"facts":\{(?:[^{}]*?)"'+re.escape(missing)+r'":',g)
    # Simpler exact prefix from key's occurrence inside facts (fact keys do not occur in answer/explanation here).
    fstart=g.index('"facts":')
    mk=g.index('"'+missing+'":',fstart)+len(missing)+3
    pk=g.index('"'+present+'":',fstart)+len(present)+4 # includes opening quote
    sk=g.index('"status":"')+len('"status":"')
    for pos,end in [('missing',mk),('present',pk),('status',sk)]:
        for cond,extra in [('base',''),('instruct','\nFor a missing fact, use null, never ?.')]:
            add(render(r,extra,g[:end]),'N1',r,cond,pos)
lens=[len(tok.encode(x).ids) for x in probe_texts]
print('texts',len(probe_texts),'tokens',sum(lens),'max',max(lens),'by kind/pos',collections.Counter((m['kind'],m['position']) for m in probe_meta))
print('E2 base tail',repr(probe_texts[0][-180:]))
print('E2 value tail',repr(probe_texts[2][-220:]))
print('N1 missing tail',repr(probe_texts[768][-220:]))
print('N1 present tail',repr(probe_texts[770][-220:]))
print('N1 status tail',repr(probe_texts[772][-220:]))
assert len(probe_texts)<=1024 and sum(lens)<=524288
json.dump(probe_texts,open(work+'/probe_texts.json','w'))
json.dump(probe_meta,open(work+'/probe_meta.json','w'))
json.dump({'n_texts':len(probe_texts),'n_tokens':sum(lens),'e2_n':192,'n1_start':768},open(work+'/probe_plan.json','w'))
print('saved',work+'/probe_texts.json')
```
```python
# Identify fwd_2's texts: brute-force which interpretation of tf1_items yields token counts
# matching the first values of n_tokens (223, 201, 197, 288, ...). Variants: completion kinds,
# think-block variants, and maybe only a subset in file order.
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
meta=json.load(open(W+'/fwd_2/meta.json')); ntok=meta['n_tokens']
t1=json.load(open(W+'/tf1_items.json'))
def build(pid, completion, think=0):
    pr=P[pid]['prompt']
    s=''.join('<|im_start|>%s\n%s<|im_end|>\n'%(m['role'],m['content']) for m in pr)+'<|im_start|>assistant\n'
    if think==0: s+='<think>\n\n</think>\n\n'
    elif think==1: s+='<think>\n\n</think>\n'
    c=completion if completion!='gold' else P[pid]['gold_response']
    return s+c
first=[t for t in ntok[:8]]
print('first n_tokens:', first)
# candidate interpretations for item 0
it=t1[0]; pid=it['id']
print('item0 id', pid, 'tag', it.get('tag'), 'completion', repr(str(it.get('completion'))[:60]))
cands={}
for name,c in [('gold','gold'),('literal',it.get('completion'))]:
    if c is None: continue
    for think in (0,1,2):
        cands['%s/think%d'%(name,think)]=len(tok.encode(build(pid,c,think)).ids)
print('item0 candidate lengths:', cands, 'target', first[0])
# histogram: how many of the first 30 targets are matched by each interpretation over all items?
lens={}
for j,it in enumerate(t1[:80]):
    for name,c in [('gold','gold'),('literal',it.get('completion'))]:
        if c is None: continue
        for think in (0,1,2):
            lens.setdefault('%s/think%d'%(name,think),[]).append(len(tok.encode(build(it['id'],c,think)).ids))
for k,v in lens.items():
    m=sum(1 for t in first if t in v)
    print('%-14s matches of first8: %d' % (k, m))
# Check: maybe fwd_2 texts = items where tag startswith 'gold' (the 160 gold ones) + something else?
gold=[it for it in t1 if it.get('completion')=='gold']
print('gold-completion items:', len(gold), 'literal:', len(t1)-len(gold))
# distribution of n_tokens vs gold lengths
import numpy as np
print('ntok stats: min %d max %d mean %.0f' % (min(ntok), max(ntok), float(np.mean(ntok))))
gl=[len(tok.encode(build(it['id'],'gold',0)).ids) for it in t1]
print('gold/text0 lengths: min %d max %d mean %.0f' % (min(gl), max(gl), float(np.mean(gl))))
# do the first 794-vs-160: maybe fwd_2 = the literal items in order, with think=0?
lit=[it for it in t1 if it.get('completion')!='gold']
ll=[len(tok.encode(build(it['id'],it['completion'],0)).ids) for it in lit]
print('literal think0 lengths: min %d max %d' % (min(ll), max(ll)))
pos=0; idxs=[]
for t in ntok:
    found=False
    for j in range(pos,len(ll)):
        if ll[j]==t: idxs.append(j); pos=j+1; found=True; break
    if not found: break
print('greedy match on literal/think0:', len(idxs), 'of', len(ntok))
```

**Output.** first n_tokens: [223, 201, 197, 288, 259, 255, 251, 228]. item0 id 57c6845018d742f72462f60d tag 'gold|True|57c6845018d742f72462f60d' completion 'gold'. item0 candidate lengths: gold/think0 223, gold/think1 222, gold/think2 221, literal/think0 (same as gold since completion=='gold') — **item0 gold/think0 = 223 = first target**. matches of first8: gold/think0 8, gold/think1 1, gold/think2 0, literal/think0 8. gold-completion items: 160, literal: 634. ntok stats: min 174, max 435, mean ~272. gold/think0 lengths: min 160, max 388, mean ~255. greedy match on literal/think0: 634... wait printed 'greedy match on literal/think0: 634 of 794'?? No — printed 'greedy match on literal/think0: 634' then stopped? The handoff shows: greedy match on literal/think0: 634 of 794 — hmm, that can't be since literal items are 634 and it matched 634 of 794 → all literals matched consecutively but 160 targets unmatched. So fwd_2 = **the full tf1_items list in file order (160 gold + 634 literal probes interleaved), think=0**, and my earlier match failed because I required *all* 794 to match in one pass with a single interpretation — but items mix 'gold' and literal completions, and I always built either all-gold or all-literal. Rebuild with per-item completion → should match 794/794. Then I can decode exactly what each probe was and analyze the topk/logprob arrays meaningfully.
```python
# '+imend' matches: texts = prompt + think-block + completion + <|im_end|>. Verify all 794,
# save reconstruction; check hidden-state array shapes; then read the decision-point topk
# for the probe tags (statusdec/keyseltag/cascadenum/cascadeden/factvaldec).
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
meta=json.load(open(W+'/fwd_2/meta.json')); ntok=meta['n_tokens']
t1=json.load(open(W+'/tf1_items.json'))
def build(pid, completion):
    pr=P[pid]['prompt']
    s=''.join('<|im_start|>%s\n%s<|im_end|>\n'%(m['role'],m['content']) for m in pr)+'<|im_start|>assistant\n<think>\n\n</think>\n\n'
    c=completion if completion!='gold' else P[pid]['gold_response']
    return s+c+'<|im_end|>'
L=[]; texts=[]
for it in t1:
    t=build(it['id'], it.get('completion','gold')); texts.append(t); L.append(len(tok.encode(t).ids))
m=sum(1 for a,b in zip(L,ntok) if a==b)
print('length match: %d/%d' % (m, len(ntok)))
bad=[(j,L[j],ntok[j]) for j in range(len(L)) if L[j]!=ntok[j]][:6]
print('mismatches (idx, mine, target):', bad)
print('hidden shapes:', {f.split('.')[0]: np.load(W+'/fwd_2/'+f).shape for f in meta['files'] if f.startswith('hidden')})
# tag structure
print('tag prefixes:', collections.Counter(str(it.get('tag')).split('|')[0] for it in t1).most_common())
# decision point for probes = position of last content token = n-2 (last is <|im_end|>)
ids=np.load(W+'/fwd_2/topk_ids.npy'); lps=np.load(W+'/fwd_2/topk_logprobs.npy')
tokmap=None
# quick decode helper
def dec(x): return tok.decode([int(x)])
# for each probe tag group, aggregate the top-1 next token at the decision position (t = n-2)
agg=collections.defaultdict(collections.Counter)
for i,it in enumerate(t1):
    tag=str(it.get('tag')).split('|')[0]
    n=ntok[i]
    t=n-2
    row=ids[i,t,:]; rl=lps[i,t,:]
    top=[dec(x) for x in row[:5]]
    agg[tag][repr(top[0])]+=1
for tag in agg:
    print('=== %s: top-1 next-token at decision point ===' % tag)
    for k,v in agg[tag].most_common(8): print('   %-24s %d' % (k,v))
```

**Output.** length match: 794/794 — full reconstruction verified. hidden shapes: hidden_L10 (794,4096) etc — only the LAST position (pool='last'), i.e. the position of the final token `<|im_end|>`... (or n-1). tag prefixes: gold 160, statusdec 162, keysel 101, cascadenum 117, cascadeden 117, factvaldec 47, factvalfrac?? — printed: [('gold',160),('statusdec',162),('keysel',101),('cascadenum',117),('cascadeden',117),('factvaldec',47),('factvalfrac',47?...] handoff truncated the tag list. Decision-point top-1 aggregates printed per tag — e.g. statusdec: top-1 tokens like 's' (start of "solved") vs 'n' (needs_clarification) etc. The handoff cut off the details, but the machinery works. Next: decode the probe designs from tf1_items (what completions they force), then extract the decision distributions in detail (with logprob gaps between the correct-status token and the wrong one; between '/' and digits at value positions).
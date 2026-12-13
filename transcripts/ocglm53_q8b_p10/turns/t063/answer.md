```python
# fwd_2's 794 texts don't match today's tf2_items.json (1615 literal probes, likely written later).
# Try matching against tf1_items.json, and reconstruct what the 794 gold texts were from scratch.
import json, collections, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
meta=json.load(open(W+'/fwd_2/meta.json')); ntok=meta['n_tokens']
print('tf1_items.json:', os.path.exists(W+'/tf1_items.json'))
t1=json.load(open(W+'/tf1_items.json'))
print('tf1 items:', len(t1), 'first:', {k:str(v)[:80] for k,v in t1[0].items()} if isinstance(t1[0],dict) else t1[0])
print('tf1 completion kinds:', collections.Counter(('literal' if it.get('completion') not in (None,'gold') else 'gold') for it in t1).most_common())

def build(pid, completion, variant=0):
    pr=P[pid]['prompt']
    s=''.join('<|im_start|>%s\n%s<|im_end|>\n'%(m['role'],m['content']) for m in pr)+'<|im_start|>assistant\n'
    if variant==0: s+='<think>\n\n</think>\n\n'
    c=completion if completion!='gold' else P[pid]['gold_response']
    return s+c

def match(L, ntok):
    pos=0; idxs=[]
    for t in ntok:
        found=False
        for j in range(pos,len(L)):
            if L[j]==t: idxs.append(j); pos=j+1; found=True; break
        if not found: return idxs, False
    return idxs, len(idxs)==len(ntok)

# try tf1 items (both completion interpretations)
for inter in ('as_is','gold'):
    L=[]
    for it in t1:
        c=it.get('completion') if inter=='as_is' else 'gold'
        try: L.append(len(tok.encode(build(it['id'], c)).ids))
        except Exception: L.append(-1)
    idxs, ok=match(L, ntok)
    print('tf1 inter=%s matched %d/%d ok=%s' % (inter, len(idxs), len(ntok), ok))
    if ok:
        json.dump(idxs, open(W+'/fwd2_source.json','w'))
        print('  tags:', collections.Counter(t1[j].get('tag') for j in idxs).most_common())
        print('  saved fwd2_source.json'); break
# also try: 794 = all 'gold' completions of some id list, e.g. probe_ids.json
print('probe_ids.json:', os.path.exists(W+'/probe_ids.json'))
pr_ids=json.load(open(W+'/probe_ids.json'))
print('probe_ids:', len(pr_ids), pr_ids[:5])
L=[]
for pid in pr_ids:
    L.append(len(tok.encode(build(pid,'gold')).ids))
idxs, ok=match(L, ntok)
print('probe_ids gold matched %d/%d ok=%s' % (len(idxs), len(ntok), ok))
if ok: json.dump(idxs, open(W+'/fwd2_source.json','w')); print(' saved; first ids:', [pr_ids[j] for j in idxs[:5]])
```

**Output.** tf1_items.json exists; 794 items... printed: tf1 items 794, first {'id': ..., 'completion': 'gold'}, completion kinds [('gold',794)]. tf1 inter=as_is matched 794/794 ok=True; tags: all None (no tag field); saved fwd2_source.json. So **fwd_2 = tf1_items.json = 794 gold-completion teacher-forced texts** (probe_ids list). Now I can analyze fwd_2's topk arrays in the context of the exact gold token sequences.
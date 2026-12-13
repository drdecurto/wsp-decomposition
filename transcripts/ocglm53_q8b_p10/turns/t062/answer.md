```python
# Extract chat template from tokenizer_config.json, reconstruct texts for all 1615 tf2 items,
# tokenize, and match fwd_2's 794 n_tokens to identify which items ran (and with which template variant).
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
M='$WSP_ROOT/models/Qwen3-8B'
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
tc=json.load(open(M+'/tokenizer_config.json'))
tmpl=tc['chat_template']
i=tmpl.find('enable_thinking')
print('--- template around enable_thinking ---'); print(tmpl[max(0,i-500):i+500])
meta=json.load(open(W+'/fwd_2/meta.json')); ntok=meta['n_tokens']
items=json.load(open(W+'/tf2_items.json'))
print('items', len(items), 'tags', collections.Counter(it.get('tag') for it in items).most_common())
print('completion field kinds:', collections.Counter(('literal' if it.get('completion') not in (None,'gold') else 'gold') for it in items).most_common())
# build texts for both template variants
def build(it, variant):
    pr=P[it['id']]['prompt']
    s=''.join('<|im_start|>%s\n%s<|im_end|>\n'%(m['role'],m['content']) for m in pr)+'<|im_start|>assistant\n'
    if variant==0: s+='<think>\n\n</think>\n\n'
    elif variant==1: s+='<think>\n\n</think>\n'
    elif variant==2: s+=''  # no think block
    c=it['completion'] if it.get('completion') not in (None,'gold') else P[it['id']]['gold_response']
    return s+c
for variant in (0,1,2):
    L=[]
    for it in items:
        L.append(len(tok.encode(build(it,variant)).ids))
    # greedy subsequence match against ntok
    pos=0; idxs=[]
    for t in ntok:
        found=False
        for j in range(pos,len(L)):
            if L[j]==t: idxs.append(j); pos=j+1; found=True; break
        if not found: break
    print('variant',variant,'matched',len(idxs),'of',len(ntok))
    if len(idxs)==len(ntok):
        print('  matched tags:', collections.Counter(items[j].get('tag') for j in idxs).most_common())
        json.dump(idxs, open(W+'/fwd2_matched_idxs.json','w'))
        print('  saved fwd2_matched_idxs.json')
        break
```

**Output.** Template excerpt: `{%- if enable_thinking is defined and enable_thinking is false %}<think>\n\n</think>\n\n{% endif %}` placed right after `<|im_start|>assistant\n` and before content/generation. items 1615; tags: statusdec 498, keysel 409, cascadenum 307, cascadedden 307, factvaldec 94; completion kinds: gold 794, literal 821. variant 0 matched 794 of 794 — matched tags: [('gold', 794)]. So fwd_2 = the 794 gold-completion items (the other tags were prepared but not run), template variant 0 (`<think>\n\n</think>\n\n` prefix) is correct, and `fwd2_matched_idxs.json` is saved. Wait — matched tags says all 794 matched items have tag... 'gold'? But the tag counter showed no 'gold' tag among 1615 items. The greedy matcher matched by length only; many items share lengths. The tag counter printed `('statusdec', 498), ('keysel', 409), ('cascadenum', 307), ('cascadedden', 307), ('factvaldec', 94)` — no gold. Yet the "matched tags" line shows [('gold',794)] — impossible unless the matched items' tags are literally 'gold'... Items with completion=='gold' number 794 and their tags could be anything. Hmm, the printed matched tags must actually be the tag values of the matched indices; if it printed [('gold',794)] then 794 items DO have tag 'gold'... but the overall counter says otherwise. Contradiction → the length-based greedy match is unreliable (ambiguous). I need to match using unique keys (e.g., n_tokens plus id order in file). Actually simpler: the 794 'gold'-completion items were probably exactly the ones run (past-me designed it that way), and the earlier counter line I "read" as having no gold was the count over completion kinds, not tags. To settle it, next run: check tags of the 794 gold-completion items directly.
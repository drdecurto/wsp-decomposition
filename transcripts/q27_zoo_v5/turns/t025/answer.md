

The row length (414) is right-padded; valid length ≈ prompt+completion tokens. Let me align **completion-level** tokenization (self-consistent) to the logprob tail, then bucket each completion token by semantic segment.

```python
# H: align completion tokens to logprob tail; per-segment mean logprob; locate where original is confident vs not
import json, numpy as np
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
lp=np.load(WORK+'/fwd_3/token_logprobs.npy')
items=json.load(open(WORK+'/tf_items2.json'))
gold_by_id={json.loads(l)['id']:json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')}
def seg_of(s,e,spans):
    for name in ['status','answer','facts','explanation']:
        a,b=spans[name]
        if a<=s<=b: return name
    return 'json_struct'
seg_acc={k:[] for k in ['status','answer','facts','explanation','json_struct']}
# answer-value-only vs answer-key
ansval=[]; statusval=[]; factval=[]
fam_answer={'rate':[],'energy':[],'affine':[],'mean':[],'variance':[],'product':[]}
view_answer={v:[] for v in ['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']}
conf_bins={'status_hi':0,'ans_hi':0,'n':0}
# verify alignment for item 0
r=gold_by_id[items[0]['id']]; c=r['gold_response']; cids=tok.encode(c,add_special_tokens=False)
nv=int((~np.isnan(lp[0])).sum()); Nc=len(cids)
print('item0 N_valid', nv, 'N_completion', Nc, '=> N_prompt+1', nv-Nc)
# build spans for an example
g=json.loads(c)
si=c.find('"status"'); svs=c.find('"', si+8); se=c.find('"',svs+1)+1
ai=c.find('"answer"'); depth=0
for k in range(ai,len(c)):
    if c[k]=='{': depth+=1
    elif c[k]=='}':
        depth-=1
        if depth==0: ae=k; break
fi=c.find('"facts"'); depth=0
for k in range(fi,len(c)):
    if c[k]=='{': depth+=1
    elif c[k]=='}':
        depth-=1
        if depth==0: fe=k; break
ei=c.find('"explanation"')
print('example completion:\n', c)
print('spans status',(si,se),'answer',(ai,ae+1),'facts',(fi,fe+1),'expl',(ei,len(c)))
```
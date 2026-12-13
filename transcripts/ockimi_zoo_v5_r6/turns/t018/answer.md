```python
# Recover prompt/completion boundaries from the fixed Qwen chat template so scores measure only gold JSON tokens.
import re
path='$WSP_ROOT/models/Qwen3-8B/tokenizer.json'
tj=json.load(open(path))
print('tokenizer chat template',str(tj.get('chat_template'))[:2500])
print('added tokens tail',tj.get('added_tokens',[])[-8:])
# Candidate standard Qwen3 no-thinking template
def prompt_text(r):
    sys=r['prompt'][0]['content']; usr=r['prompt'][1]['content']
    return f'<|im_start|>system\n{sys}<|im_end|>\n<|im_start|>user\n{usr}<|im_end|>\n<|im_start|>assistant\n'
selrows=devset+trsel
meta=json.load(open(f3+'/meta.json'))
for i in range(3):
    r=selrows[i]
    pe=tok.encode(prompt_text(r),add_special_tokens=False).ids
    ge=tok.encode(r['gold_response'],add_special_tokens=False).ids
    full=tok.encode(prompt_text(r)+r['gold_response'],add_special_tokens=False).ids
    print(i,'prompt',len(pe),'gold',len(ge),'full',len(full),'meta',meta['n_tokens'][i], 'prompt end',tok.decode(pe[-12:]),'gold start',tok.decode(ge[:12]))
# if exact total, compute masks
starts=[]; totals=[]
for r in selrows:
    pe=tok.encode(prompt_text(r),add_special_tokens=False).ids
    ge=tok.encode(r['gold_response'],add_special_tokens=False).ids
    starts.append(len(pe)); totals.append(len(pe)+len(ge))
print('total offsets exact',sum(a==b for a,b in zip(totals,meta['n_tokens'])),'diff counts',collections.Counter(np.array(meta['n_tokens'])-np.array(totals)))
print('valid lp counts vs total-1 diff',collections.Counter(np.sum(~np.isnan(lp),axis=1)-np.array(meta['n_tokens'])))
json.dump({'starts':starts,'totals':totals},open(work+'/tf768_offsets.json','w'))
# response-only scores, treating lp at position start-1 as first gold token
scores=[]
for i,(s,t) in enumerate(zip(starts,totals)):
    vals=lp[i,max(0,s-1):t-1]
    scores.append(float(np.nanmean(vals)))
print('gold-only mean',np.mean(scores),'dev/transfer',np.mean(scores[:512]),np.mean(scores[512:]),'range',min(scores),max(scores))
```

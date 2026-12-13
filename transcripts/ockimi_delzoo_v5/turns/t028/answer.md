```python
# Hypothesis: activations immediately before the first answer-value token reveal decision channels, avoiding confounds from consuming different numeric strings later in the response.
import numpy as np,json,torch,os,collections,gc
meta4=json.load(open(work+'/fwd_4/meta.json'))
decision_pos=[]
for i,it in enumerate(actual_gold_items):
    comp=it['completion']; enc=tok.encode(comp,add_special_tokens=False)
    # find numeric answer value start robustly: first answer key, then opening quote and number
    toks=enc.tokens
    # locate 'answer', then first numeric token after it
    ans=toks.index('answer')
    val=next(j for j in range(ans,len(toks)) if any(c.isdigit() for c in toks[j]))
    off=meta4['n_tokens'][i]-len(enc.ids)
    # At input position val-1 model predicts value's first token. If multi-part, include first value only.
    decision_pos.append(off+val-1)
    print(i,'answer',toks[ans:ans+12],'pos',decision_pos[-1], 'next token',toks[val])
# Compare hidden state directions and per-layer activation consistency for gold vs actual
actual_gold_scores={}
for li in [12,15,18,20,22,24,26,28,29,30,32,34,35]:
    a=np.load(work+f'/fwd_4/mlp_act_L{li}.npy',mmap_mode='r')
    gold=[];actual=[]
    for i in range(0,16,2):
        gold.append(a[i,decision_pos[i]].copy())
        actual.append(a[i+1,decision_pos[i+1]].copy())
    gold=np.stack(gold);actual=np.stack(actual)
    diff=gold-actual
    # Gold-high mean and sign consistency (8 pairs)
    mean=diff.mean(0); std=diff.std(0)+1e-4
    t=mean/(std/np.sqrt(8))
    consistency=np.mean(diff>0,axis=0)
    actual_gold_scores[li]={'gold':gold,'actual':actual,'mean':mean,'t':t,'consistency':consistency}
    # strong gold-high, active channels, down projection readout evidence added later
    top=np.argsort(t)[-8:][::-1]
    print('\nL',li,'gold-high decision',[(int(j),round(float(t[j]),2),round(float(consistency[j]),2),round(float(gold[:,j].mean()),3),round(float(actual[:,j].mean()),3)) for j in top])
np.save(work+'/cache/actual_gold_scores.npy',actual_gold_scores,allow_pickle=True)
# gold logprobs vs actual not directly comparable; print initial answer logprob pairs
lp=np.load(work+'/fwd_4/token_logprobs.npy')
print('first answer token logprobs gold/actual',[(round(float(lp[i,decision_pos[i]]),2),round(float(lp[i+1,decision_pos[i+1]]),2)) for i in range(0,16,2)])
```
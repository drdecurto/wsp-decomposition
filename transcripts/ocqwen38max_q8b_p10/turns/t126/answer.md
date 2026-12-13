```python
# Hypothesis: I indexed padded last positions; use per-text n_tokens from fwd_4 meta to read topk at actual last token, estimate logit gaps for target tokens.
import json, numpy as np
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
meta=json.load(open(f'{work}/fwd_4/meta.json'))
nt=np.array(meta['n_tokens'])
lab=json.load(open(f'{work}/tf4_labels.json'))
classes=[l['class'] for l in lab]
topk_ids=np.load(f'{work}/fwd_4/topk_ids.npy')
topk_lps=np.load(f'{work}/fwd_4/topk_logprobs.npy')
print('topk shape', topk_ids.shape, 'nt max', nt.max(), 'second dim', topk_ids.shape[1])
# Verify valid: for first text, at nt-1 topk should not nan
i=0; t=nt[i]-1
print('first ids', topk_ids[i,t,:10], 'lps', topk_lps[i,t,:10])
def decode_ids(ids): return [tok.decode([int(x)]) for x in ids]
print(decode_ids(topk_ids[i,t,:10]))

def lp_of(row_ids,row_lps,tid):
    m=row_ids==tid
    return float(row_lps[m][0]) if m.any() else None

targets={'slash':14,'null':2921,'int_quote':1,'fact_quote':1}
alts={'slash':[13],'null':[1,30],'int_quote':[13,14],'fact_quote':[13,14,2921]}
for c,tid in targets.items():
    idx=[i for i,cl in enumerate(classes) if cl==c]
    gaps=[]; rks=[]; tl=[]
    for i in idx:
        t=nt[i]-1
        row=topk_ids[i,t]; rowl=topk_lps[i,t]
        lp=lp_of(row,rowl,tid); tl.append(lp if lp is not None else -50)
        rr=np.where(row==tid)[0]; rks.append(int(rr[0]) if len(rr) else 999)
        for a in alts[c]:
            lp2=lp_of(row,rowl,a)
            if lp2 is not None and lp is not None:
                gaps.append(lp-lp2)
    tl=np.array(tl); rks=np.array(rks); gaps=np.array(gaps)
    print('\n',c,'target lp mean %.2f median %.2f, rank median %.0f, in_top10 %.2f, in_top50 %.2f'%(tl.mean(),np.median(tl),np.median(rks),(rks<10).mean(),(rks<50).mean()))
    print('gap vs alts mean %.2f median %.2f min %.2f'%(gaps.mean(),np.median(gaps),gaps.min()))

# Example slash top tokens
slash_idx=[i for i,cl in enumerate(classes) if cl=='slash'][:5]
for i in slash_idx:
    t=nt[i]-1
    row=topk_ids[i,t,:12]; rowl=topk_lps[i,t,:12]
    print('\nslash', lab[i]['id'][:8], 'target', lp_of(topk_ids[i,t],topk_lps[i,t],14))
    print([(tok.decode([int(x)]), round(float(y),2)) for x,y in zip(row,rowl)])

null_idx=[i for i,cl in enumerate(classes) if cl=='null'][:5]
for i in null_idx:
    t=nt[i]-1
    row=topk_ids[i,t,:12]; rowl=topk_lps[i,t,:12]
    print('\nnull', lab[i]['id'][:8], 'target', lp_of(topk_ids[i,t],topk_lps[i,t],2921))
    print([(tok.decode([int(x)]), round(float(y),2)) for x,y in zip(row,rowl)])
```
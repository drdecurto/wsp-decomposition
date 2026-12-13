```python
# Hypothesis: tokenizers displays literal newlines as '?', but matching failed because saved forward gold completions were compact and assistant start alignment is off; use sequence alignment against top-k token ids, allowing low-probability forced tokens.
# Search all positions for the exact gold compact token sequence in top-k candidates, maximizing mean rank/score.
ge=tok.encode(prac[tf16[0]['id']]['gold_response']); ids=ge.ids
for st in range(270,295):
    ranks=[]; lps=[]
    for j,x in enumerate(ids[:25]):
        if st+j>=T2.shape[1]:break
        arr=T2[0,st+j]; where=np.where(arr==x)[0]
        ranks.append(int(where[0]) if len(where) else 99)
        lps.append(float(L2[0,st+j,where[0]]) if len(where) else -99)
    print(st,'ranks',ranks[:12],'mean',np.mean(ranks),'lps',np.round(lps[:12],1))
# print local raw tokenization of pretty response with repr to see actual tokens
print('gold raw',repr(prac[tf16[0]['id']]['gold_response'][:150]))
print('compact tokens',list(zip(ge.ids[:20],ge.tokens[:20])))
```
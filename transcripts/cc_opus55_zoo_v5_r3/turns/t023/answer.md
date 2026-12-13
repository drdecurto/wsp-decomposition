```python
# Hypothesis: decision-point distribution in model-style prefix; gold numerator first digit vs top1.
d='fwd_3/'; mt=json.load(open(d+'meta.json')); ntok=np.array(mt['n_tokens']); last=ntok-1
tki=np.load(d+'topk_ids.npy'); tkl=np.load(d+'topk_logprobs.npy')
L=[];T=[]
for i in range(len(M)):
    ids=list(tki[i,last[i]]); lps=tkl[i,last[i]]; f=M['first'][i]
    L.append(lps[ids.index(f)] if f in ids else -20); T.append(ids[0])
M['lp3']=L; M['top3']=[tok.decode([int(t)]) for t in T]
print('top1==gold',(np.array(T)==M['first']).mean(), 'mean p',np.exp(M.lp3).mean())
print(M.top3.value_counts().head(8).to_dict())
open('notes.md','w').write("""# notes
- work dir = cwd. split.json: tune/hold group ids (100/100), views exclude 'units'.
- Pass1 original gen on diag1.json (512 tune rows): acc 12.7%. failures: wrong_answer 346 (244 decimals in answer, e.g. "8502.5555" instead of "76523/9"), wrong_facts 58, wrong_status 29, cut 12.
- Teacher-forced 'items' append <|im_end|>; use raw texts with TPL (verified token count) for pool=last.
- Pass3: model-style prefix up to answer value (tf3_texts.json, meta tf2_meta.csv): mlp_act all layers at decision position.
""")
```
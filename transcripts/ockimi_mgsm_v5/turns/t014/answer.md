```python
# Correctly align label decisions by scanning top-k traces rather than assuming the final padded position.
ns=json.load(open(fw+'/meta.json'))['n_tokens']
for i in range(16):
    n=ns[i]
    print('\n',i,meta2[i]['kind'],meta2[i]['group_id'],'n',n,'tail',repr(its2[i]['completion'][-25:]))
    for t in range(n-10,n):
        ids=topids[i,t]; lps=toplp[i,t]
        top=tok.decode([int(ids[0])]);
        def score(tid):
            w=np.where(ids==tid)[0]
            return round(float(lps[w[0]]),2) if len(w) else None
        print(t,repr(top),round(float(lps[0]),2),'Ans',score(16141),'Ru1',score(59527),'Ru2',score(46974),'star',score(334),'eos',score(151645))
    if i>=3:break
# reconstruct chat template token counts candidates
r=byid[its2[0]['id']]
sysp=r['prompt'][0]['content']; userp=r['prompt'][1]['content']
raws=[f'<|im_start|>system\n{sysp}<|im_end|>\n<|im_start|>user\n{userp}<|im_end|>\n<|im_start|>assistant\n',
      f'<|im_start|>system\n{sysp}<|im_end|>\n<|im_start|>user\n{userp}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n']
for raw in raws:
    print('prompt tokens',len(tok.encode(raw).ids),'with comp',len(tok.encode(raw+its2[0]['completion']).ids),'target n',ns[0])
```
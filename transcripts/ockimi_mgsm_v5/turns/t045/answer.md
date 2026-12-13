```python
# Hypothesis: residual Russian labels are still localized while English/Swahili errors are earlier markdown-prefix decisions; compare their final-position activations and edited top-k choices.
F='fwd_7'
mt=json.load(open(F+'/meta.json')); print(mt)
topids=np.load(F+'/topk_ids.npy'); toplp=np.load(F+'/topk_logprobs.npy'); act=np.load(F+'/mlp_act_L35.npy',mmap_mode='r'); h36=np.load(F+'/hidden_L36.npy',mmap_mode='r')
print('shapes',topids.shape,act.shape,h36.shape)
for i,m in enumerate(meta16):
 text=items16[i]['completion']; ids=tok.encode(text,add_special_tokens=False).ids; n=mt['n_tokens'][i]; st=n-len(ids)
 print('\n',i,m['language'],m['kind'],m['group_id'],'n',n,'suffix',len(ids),'alignment',st)
 # last 10 actual tokens, next-token argmax, activation of edited columns at each predicting position
 for t in range(max(st,n-12),n):
  actual=ids[t-st] if t< n-1 else None
  pred=int(topids[i,t,0]); nxt=int(topids[i,t,1]); gap=float(toplp[i,t,0]-toplp[i,t,1])
  print(t,repr(tok.decode([actual]) if actual is not None else '<last>'),'pred',repr(tok.decode([pred])),pred,'2nd',repr(tok.decode([nxt])),'a1782/7624',np.round(act[i,t,[1782,7624]],2).tolist(),'gap',round(gap,2))
```
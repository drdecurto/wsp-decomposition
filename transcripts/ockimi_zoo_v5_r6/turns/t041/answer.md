```python
# Inspect prompt tokenization and gold fields so a contrastive teacher-forced probe can target rational vs decimal answers and string facts.
r=next(r for r in rows if r['split']=='practice')
print('PROMPT',r['prompt'])
print('WORLD',r['world'],'GOLD',r['gold_response'])
print('tokenizer methods',[x for x in dir(tok) if not x.startswith('_')])
enc=tok.encode(r['gold_response']); print('gold ids',enc.ids[:30]); print('gold toks',enc.tokens[:30])
print('offsets item metadata lengths',len(items),len(starts),len(totals))
# Exact per-token TF gain for one item around its completion
for i in [0,1,2]:
    rid=items[i]['id']; pr=byid[rid]
    ids=tok.encode(pr['gold_response']).ids
    print('\n',pr['family'],pr['language'],'gold prefix tokens',tok.encode(pr['gold_response']).tokens[:20])
    print('gains',np.round((lp1-lp0)[i,starts[i]-1:starts[i]+14],2).tolist())
# Summarize non-string fact schema and decimal answer incidence baseline
badfact=baddec=0
for gid,r in basegen.items():
    try: p=json.loads(r['response'])
    except: continue
    if any(not isinstance(v,str) for v in (p.get('facts') or {}).values() if not isinstance(v,(dict,list))): badfact+=1
    ans=p.get('answer') or {}
    if any(isinstance(v,str) and '.' in v for v in ans.values()): baddec+=1
print('baseline nonstring facts',badfact,'decimal answers',baddec)
```
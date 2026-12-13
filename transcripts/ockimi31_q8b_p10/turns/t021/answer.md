```python
# Quantify the late reasoning effect: gold value tokens after an explanation versus before it.
def completion_start_index(r,completion):
 pre=chat_text(r,'')
 # Find rendered prompt token count directly; off-by-one consistent within comparisons.
 return len(tok.encode(pre,add_special_tokens=False).ids)

def value_token_scores(item,lparr):
 r=rowmap[item['id']]; comp=item['completion']; gold=json.loads(r['gold_response'])
 e=tok.encode(chat_text(r,comp),add_special_tokens=False); n=len(e.ids)
 start=completion_start_index(r,comp)
 scores=[]; poss=[]
 # identify tokens belonging to gold answer value(s), using character offset alignment via sequential token string search
 # simpler: answer value strings tokenize, find first occurrence after 'answer' key in completion token list
 akey=tok.encode('"answer"',add_special_tokens=False).ids
 # locate numeric tokens after start and before explanation/facts, using slash/value token matching based on gold values
 vals=list(gold['answer'].values())
 for val in vals:
  vt=tok.encode(str(val),add_special_tokens=False).ids
  # search all occurrences after answer key; choose first
  for t in range(start,n-len(vt)):
   if e.ids[t:t+len(vt)]==vt:
    # score token t conditioned at t-1 => lp index t-1, accounting tool +1 offset: use both possible offsets report
    for j in range(len(vt)):
     q=t+j-1
     if 0<=q<lparr.shape[0] and np.isfinite(lparr[q]):scores.append(float(lparr[q]))
    poss.append(t);break
 return scores,start,n

l3=np.load('fwd_3/token_logprobs.npy')
for i,it in enumerate(probe):
 sc,st,n=value_token_scores(it,l3[i])
 print(i,rowmap[it['id']]['family'],'reorder' if i%2 else 'observed','respmean',round(float(np.nanmean(l3[i,st:n-1])),3),'value',round(float(np.mean(sc)),3) if sc else None,'nval',len(sc))
```
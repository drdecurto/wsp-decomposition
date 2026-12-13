```python
# Print responses properly
k=0
for x in g:
    if x['failure']=='wrong_answer' and k<8:
        k+=1; r=gd.loc[x['id']]; print('---',r.family, r.view, r.language); print(r.prompt[1]['content'][:200].replace('\n',' | ')); print('RESP',x['response'][:300]); print('GOLD',r.gold_response[:200])
```
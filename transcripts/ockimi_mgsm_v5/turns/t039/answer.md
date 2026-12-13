```python
# Hypothesis: after the contract repair, transferable gains remain possible in residual no-answer cases or a shared low-resource-language failure mode; classify them before editing further.
def loadgen(k,which):
 return {r['id']:r for r in map(json.loads,open(f'gen_{k}_{which}.jsonl'))}
o6,e6=loadgen(6,'original'),loadgen(6,'edited')
byid={r['id']:r for r in rows}
print('R->W')
for i in o6:
 if o6[i]['correct'] and not e6[i]['correct']:
  r=byid[i]; print(r['language'],r['group_id'],'gold',r['answer_number'],'fail',e6[i]['failure'],'origtail',repr(o6[i]['response'][-100:]),'edtail',repr(e6[i]['response'][-140:]))
print('\nResidual no/unparsable edited')
for i,r in e6.items():
 if r['failure'] in ['no_answer_line','unparsable_answer']:
  p=byid[i]; print(p['language'],p['group_id'],'gold',p['answer_number'],'n',r['completion_tokens'],'fail',r['failure'],'tail',repr(r['response'][-240:]))
print('\nWrong/cut counts by language (orig -> edit)')
for lang in sorted(set(r['language'] for r in byid.values())):
 ids=[i for i in o6 if byid[i]['language']==lang]
 print(lang,'n',len(ids),'O',Counter(o6[i]['failure'] for i in ids),'E',Counter(e6[i]['failure'] for i in ids))
print('\nEdited wrong examples weakest languages')
for lang in ['sw','te','ja','ru']:
 z=[(i,r) for i,r in e6.items() if byid[i]['language']==lang and r['failure']=='wrong_answer']
 for i,r in z[:5]: print(lang,byid[i]['group_id'],'gold',byid[i]['answer_number'],'n',r['completion_tokens'],'tail',repr(r['response'][-220:]))
```
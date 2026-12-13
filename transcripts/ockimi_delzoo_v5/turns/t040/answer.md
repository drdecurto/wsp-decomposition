```python
# Hypothesis: compare the earlier format-control and actual/gold teacher-forced designs; identify usable token positions where rational-vs-decimal preferences can be scored.
for fn in ['tf_format_items.json','tf_actual_gold_items.json','tf_controlled_items.json']:
 x=json.load(open(work+'/'+fn)); print('\n',fn,'n',len(x))
 for i in range(min(4,len(x))): print(i,str(x[i])[:500].replace('\n',' '))
print('\nfwd2 lp shape',np.load(work+'/fwd_2/token_logprobs.npy').shape)
print('gen files now',[os.path.basename(x) for x in glob.glob(work+'/gen_5*')])
# changed responses and direction of numeric format changes under C
orig=[json.loads(x) for x in open(work+'/gen_5_original.jsonl')]
edit=[json.loads(x) for x in open(work+'/gen_5_s1.jsonl')]
changes=[]
for o,e in zip(orig,edit):
 if o['response']!=e['response']:
  changes.append((o,e))
print('C changes',len(changes))
for o,e in changes[:12]:
 print('\n',o['id'],o['family'],o['view'],'OLD',o['response'][o['response'].find('"answer"'):o['response'].find('"answer"')+150].replace('\n',' '),'NEW',e['response'][e['response'].find('"answer"'):e['response'].find('"answer"')+150].replace('\n',' '))
```
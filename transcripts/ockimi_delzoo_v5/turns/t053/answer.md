```python
# Hypothesis: greedy accuracy is insensitive because most errors are hard arithmetic; use teacher forcing to quantify the common format failure and build a gold-likelihood panel across families/languages.
# Analyze whether edited responses become more/less rational and whether gold vs actual token LP from pass 2 indicates a real preference deficit.
for strength in ['-2','-1','1','2','4']:
 oo=[json.loads(x) for x in open(work+'/gen_6_original.jsonl')]
 ee=[json.loads(x) for x in open(work+f'/gen_6_s{strength}.jsonl')]
 def feats(r):
  s=r['response']; ans=s[s.find('"answer"'):s.find('"facts"')]
  return ('/' in ans, '.' in ans, len(ans), r['correct'])
 print(strength,'changed',sum(a['response']!=b['response'] for a,b in zip(oo,ee)),'slash orig/edit',sum(feats(x)[0] for x in oo),sum(feats(x)[0] for x in ee),'decimal',sum(feats(x)[1] for x in oo),sum(feats(x)[1] for x in ee))
# fwd2 paired gold format first: rational even, decimal odd, value positions known. Compare teacher-forced answer token logprobs.
lp2=np.load(work+'/fwd_2/token_logprobs.npy')
fi=json.load(open(work+'/tf_format_items.json'))
for i in range(0,16,2):
 # value_pos corresponds fwd4 likely; find first slash/dot token positions from offsets
 off=offsets[i]; off2=offsets[i+1]
 print(i//2,'offset',off,off2,'gold/dec prefixLP',np.nansum(lp2[i,:off]),np.nansum(lp2[i+1,:off2]),'suffix sums',np.nansum(lp2[i,off:off+12]),np.nansum(lp2[i+1,off2:off2+20]))
# Build dense TF validation set: gold and original actual on 64 diverse wrong cases (128 texts), logprobs only, no activations => cheap.
gen1=[json.loads(x) for x in open(work+'/gen_1.jsonl')]
wrong=[r for r in gen1 if not r['correct'] and r['expected_status']=='solved']
# Select 64 balanced across families/views/languages from gen1, deterministic spread
selTF=[]; seen={}
for r in wrong:
 key=(r['family'],r['view'])
 if seen.get(key,0)<2:
  selTF.append(r);seen[key]=seen.get(key,0)+1
 if len(selTF)>=64:break
print('TF selected',len(selTF),pd.Series([r['family'] for r in selTF]).value_counts().to_dict())
# Paired gold and actual completions, preserving actual generation exactly.
tfval=[]
for r in selTF:
 tfval.append({'id':r['id'],'completion':'gold'})
 tfval.append({'id':r['id'],'completion':r['response']})
json.dump(tfval,open(work+'/tfval_items.json','w'))
json.dump([r['id'] for r in selTF],open(work+'/tfval_ids.json','w'))
print('items',len(tfval),'groups',seen)
```
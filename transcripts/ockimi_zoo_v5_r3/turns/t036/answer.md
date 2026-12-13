```python
# Hypothesis: mid-layer residual-write matrices have the most reproducible training signal, and v4c may be a better transfer source than v2.
norm=pd.read_csv('adapter_norms_v2_mined.csv'); cos=pd.read_csv('adapter_cosines.csv'); r1=pd.read_csv('rank1_consensus.csv')
print('norm columns',list(norm.columns))
# normalize possible column names
print(norm.head(2).to_dict('records'))
for df,label in [(norm,'norm'),(cos,'cos')]:
 df['layer']=df['name'].str.extract(r'layers\.(\d+)').astype(int)
# show relative norm by layer/proj compact
valcol=[c for c in norm.columns if 'rel' in c or 'ratio' in c]
print('rel cols',valcol)
if valcol:
 v=valcol[0]; print(norm.pivot(index='layer',columns='proj',values=v).round(4).to_string())
# cosine averages across seed pairs per layer/proj
seedcols=[c for c in cos if '__' in c and ('s1' in c or 's2' in c) and 'v2_mined__v2_random' not in c and 'v2_mined__v3' not in c]
cos['seedmean']=cos[seedcols].mean(axis=1)
print('cos selected',seedcols)
print('mean full-delta seed cos by layer ranges')
print(cos.groupby(['proj',pd.cut(cos.layer,[-1,3,7,11,15,19,23,27,31,35])]).seedmean.mean().unstack().round(2).to_string())
print('r1 means by layer ranges')
r1['layer']=r1['name'].str.extract(r'layers\.(\d+)').astype(int)
print(r1.groupby(['proj',pd.cut(r1.layer,[-1,3,7,11,15,19,23,27,31,35])])[['v2_rank1cos','v2_topfrac','v4_rank1cos','v4_topfrac']].mean().round(2).to_string())
# concise baseline family and failures
print('baseline family: n correct wrongans wrongfacts wrongstatus')
for f in sorted(set(g['family'] for g in O)):
 gs=[g for g in O if g['family']==f]
 print(f,len(gs),sum(g['correct'] for g in gs),dict(collections.Counter(g['failure'] for g in gs if not g['correct'])))
# decimal answer incidence among parseable incorrects
cnt=collections.Counter()
for g in O:
 if g['correct']:continue
 try:p=json.loads(g['response'])
 except:cnt['unparseable']+=1;continue
 ans=p.get('answer',{})
 if not isinstance(ans,dict):cnt['badanswer']+=1;continue
 vals=list(ans.values())
 if any(isinstance(x,float) or (isinstance(x,str) and re.fullmatch(r'-?\d+\.\d+(e[+-]?\d+)?',x,re.I)) for x in vals):cnt['decimal']+=1
 elif vals:cnt['nondecimal']+=1
 else:cnt['empty']+=1
print('wrong answer representation',cnt)
```
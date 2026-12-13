```python
# Build pass-8 texts: (P) plain prompt + gold prefix to 1st answer value; (F) same but user msg + exact-fraction instruction; (N) plain prompt + gold prefix to 1st facts value (negative slot)
from fractions import Fraction
def head(row, user_suffix=''):
    s,u=row.prompt[0]['content'],row.prompt[1]['content']+user_suffix
    return f"<|im_start|>system\n{s}<|im_end|>\n<|im_start|>user\n{u}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
def cut_after(g, marker):
    i=g.index(marker)+len(marker); j=g.index('"',i)  # opening quote of first value
    return g[:j+1]
SUF='\nUse exact fractions (never decimals) for every number; reduce fractions fully.'
A_=pr[pr.group_id.isin(set(sp['A'])) & (pr.view!='units')]
cand=[]
for r in A_.itertuples():
    g=r.gold_response; gj=json.loads(g)
    if gj['status']!='solved': continue
    vals=list(gj['answer'].values())
    if not any('/' in str(v) for v in vals[:1]): continue
    if '"answer": {' not in g or '"facts": {' not in g: continue
    cand.append(r)
random.seed(3); random.shuffle(cand)
# balance languages
bylang=collections.defaultdict(list)
for r in cand: bylang[r.language].append(r)
sel8=[r for i in range(30) for L_ in sorted(bylang) for r in bylang[L_][i:i+1]][:240]
texts=[];kind=[]
for r in sel8:
    pa=cut_after(r.gold_response,'"answer": {'); pf=cut_after(r.gold_response,'"facts": {')
    texts+= [head(r)+pa, head(r,SUF)+pa, head(r)+pf]; kind+=['P','F','N']
print(len(cand),len(sel8),collections.Counter(r.language for r in sel8).most_common(3), collections.Counter(r.family for r in sel8))
print(repr(texts[0][-120:])); print(repr(texts[2][-80:]))
ntok=sum(len(tok.encode(t).ids) for t in texts); print('tokens',ntok)
json.dump(texts,open('tf8_texts.json','w')); json.dump({'ids':[r.id for r in sel8],'kind':kind},open('tf8_meta.json','w'))
```
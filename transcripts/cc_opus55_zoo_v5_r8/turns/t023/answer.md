```python
# Build teacher-forced texts ending at the fact-value decision point ("key":) for missing vs present facts, plus status decision texts
NULL=tok.token_to_id('Ġnull'); QQ=tok.token_to_id('Ġ"?'); Q=tok.token_to_id('Ġ"')
print(NULL,QQ,Q)
def chat_prefix(r):
    s,u=r['prompt'][0]['content'],r['prompt'][1]['content']
    return f"<|im_start|>system\n{s}<|im_end|>\n<|im_start|>user\n{u}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
def fact_keys(r):
    m=re.search(r'JSON facts keys: (.*?)\.\n', r['prompt'][1]['content']); return [k.strip() for k in m.group(1).split(',')]
def resp_prefix(r, upto_key):
    gold=json.loads(r['gold_response']); st=gold['status']
    s='{\n  "status": "%s",\n  "answer": {},\n  "facts": {\n'%st if st!='solved' else None
    if st=='solved':
        ans=',\n'.join(f'    "{k}": "{v}"' for k,v in gold['answer'].items())
        s='{\n  "status": "solved",\n  "answer": {\n'+ans+'\n  },\n  "facts": {\n'
    parts=[]
    for k in fact_keys(r):
        if k==upto_key: return s+''.join(parts)+f'    "{k}":'
        v=gold['facts'][k]; parts.append(f'    "{k}": '+('null' if v is None else f'"{v}"')+',\n')
rnd=random.Random(3)
devb=[r for r in rows if r['split']=='practice' and r['group_id'] in dev_g and r['view']=='boundary']
devn=[r for r in rows if r['split']=='practice' and r['group_id'] in dev_g and r['view'] not in('boundary','units')]
rnd.shuffle(devb); rnd.shuffle(devn)
items=[]
for r in devb[:450]:
    gf=json.loads(r['gold_response'])['facts']
    miss=[k for k in fact_keys(r) if gf.get(k,0) is None]; pres=[k for k in fact_keys(r) if gf.get(k) is not None]
    if not miss: continue
    items.append(dict(id=r['id'],cls='M',key=miss[0],text=chat_prefix(r)+resp_prefix(r,miss[0])))
    if len(items)>=400: break
for r in devn[:450]:
    k=rnd.choice(fact_keys(r)); items.append(dict(id=r['id'],cls='P',key=k,text=chat_prefix(r)+resp_prefix(r,k)))
    if sum(i['cls']=='P' for i in items)>=400: break
for r in devb[450:506]: items.append(dict(id=r['id'],cls='SB',key='',text=chat_prefix(r)+'{\n  "status":'))
for r in devn[450:506]: items.append(dict(id=r['id'],cls='SN',key='',text=chat_prefix(r)+'{\n  "status":'))
print(len(items), collections.Counter(i['cls'] for i in items))
print(items[0]['text'][-250:])
json.dump(items,open('tf2_items.json','w')); json.dump([i['text'] for i in items],open('tf2_texts.json','w'))
```
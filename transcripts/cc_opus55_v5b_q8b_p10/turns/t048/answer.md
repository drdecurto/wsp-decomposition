```python
# Build TF pass: orig vs variant prompt (gen_2 suffix), cuts at response start and at decision point A
SUF="\nWrite the JSON keys in this order: status, facts, explanation, answer. In explanation, do the calculation step by step with exact fractions; then put the exact reduced fraction in answer."
def chat_text(msgs, comp):
    s=''.join(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n" for m in msgs)
    return s+"<|im_start|>assistant\n<think>\n\n</think>\n\n"+comp
cand2=[r for r in P_ if r['split']=='practice' and r['group_id'] in tuneg and r['id'] not in used and r['id'] not in set(sw)]
random.seed(5); random.shuffle(cand2); tfp=cand2[:160]
texts=[];tmeta=[]
for r in tfp:
    st_=json.loads(r['gold_response'])['status']
    for var in ['o','v']:
        msgs=[dict(m) for m in r['prompt']]
        if var=='v': msgs[1]['content']+=SUF
        for cut,comp in [('0',''),('A','{\n  "status": "'+st_+'",\n  "')]:
            texts.append(chat_text(msgs,comp)); tmeta.append((r['id'],var,cut,r['view']))
json.dump(texts,open(W+'/tf6_texts.json','w')); json.dump(tmeta,open(W+'/tf6_meta.json','w'))
print(len(texts), max(len(tok.encode(t).ids) for t in texts), sum(len(tok.encode(t).ids) for t in texts))
```
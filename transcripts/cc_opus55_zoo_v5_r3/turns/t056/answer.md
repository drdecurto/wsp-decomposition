```python
# What did the zoo-late-layer edit at s4 do to answers? look at a few responses that were wrong_answer in original
o4={x['id']:x for x in map(json.loads,open('gen_4_original.jsonl'))}
s4={x['id']:x for x in map(json.loads,open('gen_4_s4.jsonl'))}
k=0
for i in o4:
    if o4[i]['failure']=='wrong_answer' and k<5:
        k+=1; print(s4[i]['failure'],'|',s4[i]['response'][:230].replace('\n',' '),'\n G:',byid[i]['gold_response'][:90])
fr=sum(bool(re.search(r'"answer":\s*\{[^}]*\d+/\d+',s4[i]['response'])) for i in s4); fo=sum(bool(re.search(r'"answer":\s*\{[^}]*\d+/\d+',o4[i]['response'])) for i in o4)
print('fraction answers s4',fr,'orig',fo)
```
```python
# Quantify how many failures are pure formatting versus reasoning, and locate final-answer decision prefixes.
import re,collections,json,os
work='$WSP_ROOT/wsp/runs/ockimi_mgsm_v5/work'
def nums(s):
    return re.findall(r'(?<![\w])[-+]?\d[\d,]*(?:\.\d+)?',s)
for cat in ['no_answer_line','unparsable_answer','wrong_answer','cut_at_max_tokens']:
    fs=[g for g in gens if g['failure']==cat]
    gold_last=0; gold_any=0
    print('\nCAT',cat,'n',len(fs))
    for g in fs:
        gold=str(byid[g['id']]['answer_number'])
        ns=nums(g['response'])
        gold_any+=gold in [x.replace(',','') for x in ns]
        # last numeric token in response
        gl=bool(ns and ns[-1].replace(',','')==gold)
        gold_last+=gl
        if cat in ['no_answer_line','unparsable_answer']:
            print(g['language'],g['group_id'],'gold',gold,'lastnums',ns[-3:],'goldlast',gl,'tail',repr(g['response'][-100:]))
    print('gold anywhere',gold_any,'gold last numeric',gold_last)
# Correct output final-line forms and average lengths by language
print('\ncorrect Answer forms',collections.Counter(g['response'].splitlines()[-1][:20] for g in gens if g['correct']).most_common(8))
# Save pairs: completed reasoning before final answer marker for no-answer examples, plus matched correct examples.
# Tokenize some literal candidates
for s in ['Answer','Answer:','**Answer','**','Ответ','Ответ:','**Ответ','जवाब','జవాబు','答案','回答','\n\nAnswer','\n\n**Answer']:
    print(repr(s),tok.encode(s).ids)
```
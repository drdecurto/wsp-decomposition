```python
# Notes + inspect r2w and sw changes in confirm pass
open('notes.md','a').write("\n## CONFIRM pass6 (512 held-out practice, A+B s1): orig 0.727 -> 0.785, +5.9+-1.2, 34 w2r / 4 r2w; no_answer_line 32->0; ru 0.40->0.90; sw 0.49->0.44 (check).\n")
o6=ld('gen_6_original.jsonl'); e6=ld('gen_6_edited.jsonl').loc[o6.index]
x=o6.join(e6,rsuffix='_e')
for i,r_ in x[x.correct & ~x.correct_e].iterrows(): print(r_.language, r_.failure_e, repr(r_.response[-80:]), '||', repr(r_.response_e[-80:]))
sw=x[x.language=='sw']; print(pd.crosstab(sw.correct,sw.correct_e))
```
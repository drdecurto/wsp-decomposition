```python
# Inspect remaining format failures in edited transfer run; log result to notes
o7={r['id']:r for r in rd('gen_7_original.jsonl')}; e7={r['id']:r for r in rd('gen_7_edited.jsonl')}
for i,r in e7.items():
    if r['failure'] in ('no_answer_line','unparsable_answer'): print(r['language'], r['failure'], repr(r['response'][-120:]))
open('notes.md','a').write("\n## CONFIRM pass7 (512 transfer rows, A+B s1): orig 0.709 -> 0.748, +3.9+-0.9, 22 w2r / 2 r2w; no_answer_line 22->5; ru 0.57->0.84, de 0.70->0.81. sw r2w in pass6 = 2/41, 0 w2r: noise.\n")
```
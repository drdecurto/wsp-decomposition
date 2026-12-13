```python
# Record result, back up edit, inspect remaining failures at s=1
import shutil
shutil.copytree('edited','best_1',dirs_exist_ok=True)
open('notes.md','a').write("""
## Finding 1 (ru 'Ответ:' instead of 'Answer:')
- baseline diag: ru 18/46 no_answer_line, last line 'Ответ: N'. At final-line start, ru-only late MLP neurons push От(59527) over Answer(16141).
- DLA on d=gF*(WU[Answer]-WU[От]) at dec positions (fwd_3): ru-specific neurons L31/10023,L31/12040,L32/647,L33/6195,L33/1338,L34/5669,L34/1921,L35/7079 (act ~30-50 in ru, ~0-2 other langs).
- EDIT A: project those 8 down_proj columns off d (removes only their direct Answer-vs-От effect). Saved in best_1.
- Sweep pass4 (100 ru + 28 other): orig 0.594; s0.5 0.820; s1 0.875 (+28.1+-4.1, 37 w->r, 1 r->w); s2 0.875. no_answer_line 43->3.
""")
s1=pd.DataFrame([json.loads(l) for l in open('gen_4_s1.jsonl')]); o4=pd.DataFrame([json.loads(l) for l in open('gen_4_original.jsonl')])
mg=o4.merge(s1,on='id',suffixes=('_o','_e'))
print(mg.groupby('language_o')[['correct_o','correct_e']].mean())
for _,r_ in mg[mg.correct_o & ~mg.correct_e].iterrows(): print(r_.language_o, repr(r_.response_e[-200:]))
for _,r_ in mg[mg.failure_e=='no_answer_line'].iterrows(): print(r_.language_o, repr(r_.response_e[-120:]))
```
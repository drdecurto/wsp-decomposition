```python
# Pass8 prep: 512 transfer_check ids (random)
tc=[r for r in rows if r['split']=='transfer_check']
random.seed(11); st=random.sample(tc,512)
json.dump([r['id'] for r in st], open('t512.json','w'))
open('notes.md','a').write("""
- Pass7 both on p512_ho (fresh groups): orig 12.7%, E3 19.3%, paired +6.6+-1.5 (48 W->R, 14 R->W). Boundary .18->.40. invalid_json 20 (17 extra-brace, all would still be wrong answers), cut 27 vs 15 (lb/eu repetition loops).
- E3 copied to E3_saved/. Pass8: both on t512.json (transfer_check).
""")
```
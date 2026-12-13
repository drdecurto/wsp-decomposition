```python
# Read dose-response outputs: did the circuit actually flip the first key, and why did accuracy not improve?
for a in ['-1','0.5','1','2','4']:
 gs=[json.loads(x) for x in open(f'gen_4_s{a}.jsonl')]
 first=collections.Counter()
 for g in gs:
  m=re.search(r'"(\w+)"\s*:',g['response'])
  first[m.group(1) if m else 'none']+=1
 print('strength',a,'first keys',first)
 for g in gs[:1]:print(g['response'][:500].replace('\n',' '))
# changed responses at a=1
orig4=[json.loads(x) for x in open('gen_4_original.jsonl')]; om={g['id']:g for g in orig4}
gs=[json.loads(x) for x in open('gen_4_s1.jsonl')]
for g in gs:
 if g['response']!=om[g['id']]['response']:
  r=rowmap[g['id']]
  print('\n',r['family'],r['view'],'orig',om[g['id']]['failure'],'new',g['failure'])
  print('O',om[g['id']]['response'][:240].replace('\n',' '));print('N',g['response'][:400].replace('\n',' '))
```
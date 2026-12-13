```python
# Save notes; check top1 at last pos; logit lens of (answer - facts/ex) by layer and position type
open('notes.md','a').write("""- Pass1 orig 512 dev: acc 12.9%; failures mostly wrong_answer (337): model writes answer key right after status (no derivation), decimals/arith errors.
- Pass2 prompt test (256 each): instruction 'order status,facts,explanation,answer; derive with exact fractions' -> 50.8% vs 13.3% orig same items; fraction-only instr -> 23.4%. => derivation-before-answer is the lever.
- Pass3/4 TF: at key-open after status (P1) p(answer)=0.99; after facts (P2, A-order) p(ex)=.65 p(answer)=.34. Pass3 items append <|im_end|> (pool last = im_end!); use raw texts (chat_text) instead. fwd_4 = raw texts tags tf4_tags.json (P1,P2,P3,Pin) hidden/mlp_act last.
""")
D4='fwd_4/'; m4=json.load(open(D4+'meta.json')); nt4=np.array(m4['n_tokens'])
tk4=np.load(D4+'topk_ids.npy',mmap_mode='r'); tl4=np.load(D4+'topk_logprobs.npy',mmap_mode='r')
T4=pd.DataFrame(tags4,columns=['id','pt','view'])
T4['top1']=[tok.decode([int(tk4[i,nt4[i]-1,0])]) for i in range(len(T4))]
def plog(i,t):
    d=dict(zip(tk4[i,nt4[i]-1].tolist(),tl4[i,nt4[i]-1].tolist())); return d.get(t,-30)
for t,nm in [(9217,'ans'),(68053,'facts'),(327,'ex')]: T4['lp_'+nm]=[plog(i,t) for i in range(len(T4))]
print(T4.groupby('pt').top1.agg(lambda s: Counter(s).most_common(3)))
print(T4.groupby('pt')[['lp_ans','lp_facts','lp_ex']].mean().round(2))
```
```python
# Did the instruction shift first-digit toward the copy-numerator (rate)? and save notes
F3='fwd_3/'; ti3=np.load(F3+'topk_ids.npy'); tl3=np.load(F3+'topk_logprobs.npy'); n=len(items)
def pcopy(i,off):
    w=world(i); dist=w.get('distance_km')
    first=tok.encode(str(dist)).ids[0]; t=mycount[i+off]-1
    p=list(ti3[i+off,t]); return float(np.exp(tl3[i+off,t][p.index(first)])) if first in p else 0.
a=[(lab[i],pcopy(i,0),pcopy(i,n)) for i in range(n) if meta[i][1]=='rate' and lab[i]==0 and world(i).get('distance_km') is not None]
# only count cases where copy digit differs from model's own first digit
a2=[(l,x,y) for (l,x,y),i in zip(a,[i for i in range(n) if meta[i][1]=='rate' and lab[i]==0 and world(i).get('distance_km') is not None]) if str(world(i)['distance_km'])[0]!=meta[i][3][0]]
print(len(a2), np.mean([x for _,x,_ in a2]), np.mean([y for _,_,y in a2]))
open('notes.md','a').write("""
## Diagnosis (pass1, original, dev512 from dev groups): acc 0.219. wrong_answer 318 (rate 105, energy 94, mean 78, affine 41), wrong_facts 59.
- Of wrong answers: ~109 are decimal approximations of correct value (rate 78, affine 31); rest wrong mental arithmetic in decimals (energy/mean).
- Model writes answer BEFORE explanation; fraction form only when d/t irreducible -> otherwise computes decimal.
- NOTE: TF items mode appends an <|im_end|>-like token; pool=last then is NOT the prefix end. Use raw texts (render() verified).
- pass3: TF texts orig vs +instruction (exact fraction) at answer-start ' \"' (fwd_3, first 389 orig, next 389 instr).
""")
```
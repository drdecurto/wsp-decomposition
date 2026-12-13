```python
# Check what the instruction changes at answer-start: top next tokens orig vs instr
ti=np.load('fwd_3/topk_ids.npy'); tl=np.load('fwd_3/topk_logprobs.npy')
n=389; lens=np.array(json.load(open('tf_count3.json')))
print(ti.shape)
from collections import Counter
def top1(i): return tok.decode([int(ti[i,lens[i]-1,0])])
print(Counter(top1(i) for i in range(n)).most_common(8))
print(Counter(top1(i) for i in range(n,2*n)).most_common(8))
print(json.load(open('tf_texts3.json'))[0][-400:])
```
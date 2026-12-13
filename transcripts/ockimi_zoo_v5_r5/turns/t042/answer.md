```python
# Hypothesis: a held-out 128-row subset can tune dose without spending another full panel, while the complementary 128 remains confirmation; create paired dose panels including the dev128 for comparison.
rng=random.Random(90210)
v=ids.copy();rng.shuffle(v)
# Prefer family/lang/view stratification via greedy assignment to two balanced sets
A=[];B=[];ca=collections.Counter();cb=collections.Counter()
for rid in v:
 r=pr[rid]; key=(r['family'],r['language'],r['view'])
 sa=sum(ca[k] for k in key);sb=sum(cb[k] for k in key)
 if (sa,len(A))<(sb,len(B)): A.append(rid);[ca.update([k]) for k in key]
 else: B.append(rid);[cb.update([k]) for k in key]
json.dump(A,open(W+'/dose128_ids.json','w'));json.dump(B,open(W+'/confirm128_ids.json','w'))
print(len(A),len(B))
for name,x in [('dose',A),('confirm',B)]:
 print(name,collections.Counter(pr[i]['family'] for i in x),collections.Counter(pr[i]['view'] for i in x))
```
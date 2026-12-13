```python
# Next-token predictions at last valid position
NT=np.array(mt['n_tokens'])
last_ids=tki[np.arange(800),NT-1]; last_lp=tkl[np.arange(800),NT-1]
EX=327; ANS=9217; FAC=68053
for c in 'ABCDE':
    idx=np.where(M.ctx==c)[0]
    print(c, Counter(tok.decode([int(last_ids[i,0])]) for i in idx).most_common(4))
idx=np.where(M.ctx=='A')[0]
def lp_of(i,t):
    w=np.where(last_ids[i]==t)[0]; return last_lp[i,w[0]] if len(w) else -99
print('A: mean lp answer',np.mean([lp_of(i,ANS) for i in idx]),'ex',np.median([lp_of(i,EX) for i in idx]),'facts',np.median([lp_of(i,FAC) for i in idx]))
print(Counter(M.status[idx]))
```
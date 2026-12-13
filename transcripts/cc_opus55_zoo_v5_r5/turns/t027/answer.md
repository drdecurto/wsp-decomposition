```python
# fix offset: key position is nt-2 for items (pos n-2 predicts token n-1 = key? check)
for off in [2]:
    gaps=[];st=[]
    for i in range(258,514):
        t=nt[i]-off; ids_=list(tki[i,t]); l_=tkl[i,t]
        gaps.append(float(l_[ids_.index(FACTS)]) if FACTS in ids_ else -99); st.append(tok.id_to_token(int(ids_[0])))
    gaps=np.array(gaps); print(Counter(st).most_common(3), (gaps>-99).mean(), np.median(gaps[gaps>-99]) if (gaps>-99).any() else None, np.min(tkl[258:514,nt[258]-off,-1]))
```
Recovered state: baseline 15.2% (mostly wrong_answer: decimal answers written *before* any derivation). Derivation-first prompting gave 27% but broke JSON. The adapters' L35 down_proj pushes away from `"status"` at the first key. Next I'll check what's still in memory and rank tensors by norm × cross-adapter agreement.

```python
# Hypothesis: F (adapter factors) and the per-tensor table survive in memory; rank tensors by consensus-delta norm (norm*agreement)
print('F' in globals(), 'P' in globals(), 'G1' in globals())
T=pd.read_csv('tensor_stats.csv'); print(T.columns.tolist(), len(T))
T['cons']=T.norm*np.sqrt(T.meancos.clip(0))  # rough norm of mean delta
T['layer']=T.name.str.extract(r'layers\.(\d+)').astype(int); T['kind']=T.name.str.extract(r'\.(\w+_proj)')
print(T.sort_values('cons',ascending=False).head(20)[['name','norm','rel','meancos','cons']].to_string())
print(T.groupby('kind')[['norm','meancos']].mean().round(3))
```
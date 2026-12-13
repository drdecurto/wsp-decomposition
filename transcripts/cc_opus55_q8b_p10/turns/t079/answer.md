N1 works and is clean. Boundary accuracy rises from 19% to 49% at a=1, 53% at a=2 and 54% at a=3, with 0 right→wrong flips at every strength and accuracy on every non-boundary view unchanged. Before choosing a strength I'll check that non-boundary outputs are textually unchanged and what still fails on boundary.

```python
# Side effects: are non-boundary outputs textually identical? remaining boundary failures at a=2,3
go={json.loads(l)['id']:json.loads(l) for l in open('gen_9_original.jsonl')}
for s in ['1','2','3']:
    gs={json.loads(l)['id']:json.loads(l) for l in open(f'gen_9_s{s}.jsonl')}
    nb=[i for i in sw if P[i]['view']!='boundary']; bb=[i for i in sw if P[i]['view']=='boundary']
    same=sum(gs[i]['response']==go[i]['response'] for i in nb)
    q=sum('"?"' in gs[i]['response'] for i in bb)
    print(s,'nonboundary identical %d/%d'%(same,len(nb)),'boundary fails',dict(collections.Counter(gs[i]['failure'] for i in bb)),'"?" left',q)
```
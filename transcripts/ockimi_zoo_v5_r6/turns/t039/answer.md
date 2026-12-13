```python
# Hypothesis: the all-recipe edit mainly learned JSON ordering; v4's GSM8K-trained attention/output circuits are the missing arithmetic/rational-answer mechanism.
# Rank attention and MLP modules by cross-seed reproducibility and inspect actual candidate-2 prefix changes.
for proj in ['q_proj','k_proj','v_proj','o_proj']:
    print('\n',proj)
    zz=[x for x in rank if proj in x[0]] if False else []
    for n,g in sorted(geo.items(),key=lambda kv:kv[1]['cos_all'],reverse=True):
        if proj in n:
            print(n,'all',round(g['cos_all'],3),'cross',round(g['cos_cross'],3),'v2/v4',round(g['cos_v2seed'],3),round(g['cos_v4seed'],3),'norm',round(g['norm_mean'],2))
# Where generations actually differ candidate2
og=loadgen(WORK+'/gen_5_original.jsonl'); eg=loadgen(WORK+'/gen_5_edited.jsonl')
diff=[i for i in og if og[i]['response']!=eg[i]['response']]
print('\nDifferent responses',len(diff),'of',len(og))
for i in diff[:5]:
    print('\n',i,og[i]['family'],og[i]['view'],'orig correct',og[i]['correct'],'edit',eg[i]['correct'])
    print('O',og[i]['response'].replace('\n',' ')[:350])
    print('E',eg[i]['response'].replace('\n',' ')[:350])
# Decode logit lens directions to see their semantic identities
ll=json.load(open(WORK+'/logitlens.json'))
for k,v in ll.items():
    print(k,[(tok.decode([i]),round(x,3)) for i,x in zip(v['top_ids'][:6],v['top_vals'][:6])])
```
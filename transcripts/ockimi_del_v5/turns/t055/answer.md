```python
# Build final localization/validation prompts with natural prefixes and separate candidate families; preserve old edit.
# Candidate set variants for dose-response: current decimal6; add high-selectivity neurons and remove potentially harmful ones.
variants={
 'decimal6':{33:[6972],34:[658],35:[11428,6253,10596,5650]},
 'core4':{33:[6972],34:[658],35:[11428,6253]},
 'selective8':{33:[6972,2325],34:[658,4628,10578],35:[11428,6253,10596,5650]},
 'broad12':{33:[6972],34:[658,4628,10578,1902,4661],35:[11428,6253,10596,5650,5322,2386]},
}
json.dump(variants,open(W+'/variants.json','w'))
# Evaluate direct predicted effects of each variant on paired states
for vn,vv in variants.items():
    gains=[]; rg=[]
    for l,ns in vv.items():
        Al,vals,c=layer_data[l]
        gains.extend([float((-vals[1::2,n]).mean()) for n in ns]);rg.extend([float((-vals[::2,n]).mean()) for n in ns])
    print(vn,'dec gain sum',sum(gains),'rat gain sum',sum(rg),'n',len(gains))
# Save notes
with open(W+'/notes.md','a') as f:
    f.write('\nPass7 decimal6 paired 128: accuracy unchanged 25%; 79/128 responses changed, mostly shorter explanations and truncation of decimals, but no wrong->right. It can produce slash in a few cases (es rate 11.176... -> 11/17), but generally strips fractional part rather than recovering numerator/denominator. Need avoid retaining as-is; test targeted variants / broader mechanism.\n')
```
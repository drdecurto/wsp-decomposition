```python
# Hypothesis: sweep the v4c late-gate edit on prompts not used in the prior paired test to check whether its effect has a useful dose-response.
import json, random
used_ids=set(json.load(open("trial_ids.json")))
cand=[r for r in sample if r["id"] not in used_ids]
random.seed(345); random.shuffle(cand)
hold=cand[:128]
with open("trial2_ids.json","w") as f: json.dump([r["id"] for r in hold],f)
print("sweep prompts",len(hold),"distinct groups",len(set(r["group_id"] for r in hold)))
``` 

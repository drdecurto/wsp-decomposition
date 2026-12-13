<|open|>call tool="analysis" code="  // Hypothesis: dose response remains monotone through x6 with no regressions on this enriched set; quantify per-language and paired transitions to choose a conservative final strength and use the last two passes for broad validation.
import glob, os, json, numpy as np, pandas as pd
files=sorted(glob.glob('gen_8_s*.jsonl'))
print(files)
res={}
for f in files:
 rr=[json.loads(x) for x in open(f)]; key=os.path.basename(f)[7:-6]
 res[key]={r['id']:r for r in rr}
 print('\n',key,'acc',np.mean([r['correct'] for r in rr]),'fail',Counter(r['failure'] for r in rr),'meanlen',np.mean([r['completion_tokens'] for r in rr]))
 print(pd.DataFrame(rr).groupby('language')['correct'].agg(['mean','count']).round(3).to_dict('index'))
# transitions across doses
orig={r['id']:r for r in map(json.loads,open('gen_8_original.jsonl'))}
for key in res:
 cur=res[key]
 wr=[i for i in cur if not orig[i]['correct'] and cur[i]['correct']]
 rw=[i for i in cur if orig[i]['correct'] and not cur[i]['correct']]
 print(key,'WR',[(byid[i]['language'],byid[i]['group_id'],orig[i]['failure']) for i in wr], 'RW',[(byid[i]['language'],byid[i]['group_id'],cur[i]['failure']) for i in rw])
# cases changing between x4 and x6
hi=res.get('2') or res[list(res)[-1]]; mid=res.get('1.66667') or res[list(res)[-2]]
for i in hi:
 if hi[i]['correct']!=mid[i]['correct'] or hi[i]['failure']!=mid[i]['failure']:
  print('dosechange',byid[i]['language'],byid[i]['group_id'],'x4',mid[i]['correct'],mid[i]['failure'],'x6',hi[i]['correct'],hi[i]['failure'],'tail',repr(hi[i]['response'][-90:]))
"<|close|>response<|sep|><|close|>message<|sep|>
```python
# Hypothesis: at decision positions in fwd_4, the target tokens (/ or null) are suppressed relative to ./quote; we can compute RMSNorm-correct residual directions and size the needed logit boost.
import json, numpy as np

work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
lab = json.load(open(f'{work}/tf4_labels.json'))
classes = [l['class'] for l in lab]
ids = np.array([l['id'] for l in lab])

topk_ids = np.load(f'{work}/fwd_4/topk_ids.npy')
topk_lps = np.load(f'{work}/fwd_4/topk_logprobs.npy')
print('topk', topk_ids.shape)

TOK = {'slash':14, 'dot':13, 'quote':1, 'null':2921, 'qmark':30, 'colon':25, 'space':220}
targets = {'slash':14, 'null':2921, 'int_quote':1, 'fact_quote':1}
alts = {'slash':[13], 'null':[1,30], 'int_quote':[14,13], 'fact_quote':[2921,14]}

def get_lp(row_ids, row_lps, tid):
    m = row_ids == tid
    if m.any(): return float(row_lps[m][0])
    return None

stats = {}
for c, tid in targets.items():
    idx = [i for i,cl in enumerate(classes) if cl==c]
    tg = []
    altg = {a: [] for a in alts[c]}
    ranks = []
    for i in idx:
        rids = topk_ids[i, -1]
        rlps = topk_lps[i, -1]
        lp = get_lp(rids, rlps, tid)
        tg.append(lp if lp is not None else -100.0)
        rank = np.where(rids == tid)[0]
        ranks.append(int(rank[0]) if len(rank) else 999)
        for a in altg:
            lp2 = get_lp(rids, rlps, a)
            altg[a].append(lp2 if lp2 is not None else -100.0)
    tg = np.array(tg); ranks=np.array(ranks)
    print('\nclass', c, 'n', len(idx))
    print('target lp mean %.2f median %.2f, rank median %d, top5 frac %.2f' % (tg.mean(), np.median(tg), np.median(ranks), (ranks<5).mean()))
    for a, vals in altg.items():
        vals=np.array(vals)
        print('alt', a, 'lp mean %.2f median %.2f; gap target-alt mean %.2f median %.2f' % (vals.mean(), np.median(vals), (tg-vals).mean(), np.median(tg-vals)))
    stats[c] = (tg, altg, ranks)

# Show a few slash examples top tokens
print('\nSlash examples top10')
slash_idx = [i for i,cl in enumerate(classes) if cl=='slash']
for i in slash_idx[:5]:
    rids = topk_ids[i,-1,:10]; rlps = topk_lps[i,-1,:10]
    toks = []
    for tid, lp in zip(rids, rlps):
        try: s = tok.decode([int(tid)])
        except: s = '?'
        toks.append(f'{s!r}:{lp:.1f}')
    print(lab[i]['id'][:8], 'target / lp', get_lp(topk_ids[i,-1], topk_lps[i,-1], 14), ' | ', ' '.join(toks))

print('\nNull examples top10')
null_idx = [i for i,cl in enumerate(classes) if cl=='null']
for i in null_idx[:5]:
    rids = topk_ids[i,-1,:10]; rlps = topk_lps[i,-1,:10]
    toks = []
    for tid, lp in zip(rids, rlps):
        try: s = tok.decode([int(tid)])
        except: s = '?'
        toks.append(f'{s!r}:{lp:.1f}')
    print(lab[i]['id'][:8], 'target null lp', get_lp(topk_ids[i,-1], topk_lps[i,-1], 2921), ' | ', ' '.join(toks))
```
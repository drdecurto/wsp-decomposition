```python
# Hypothesis: the edit shifts answer format decimal->fraction monotonically; quantify format per strength.
open(f'{W}/notes.md','a').write("- Pass1 orig diag512 acc 16.6%. wrong_answer 313 (233 decimal answers when gold is fraction!). Decimal-vs-fraction is main failure.\n- Pass2 TF: hint ('write fraction') direction at decision pos (after answer value quote) very consistent at L14-18 (cos .88).\n- Edit E1: L16 down_proj += md16 (hint diff) x u (u=mean act at decision pos / |.|^2). Pass3 sweep128: a=1 +0.8, 2 +3.1, 3 +4.7, 4 +5.5 (7 w->r, 0 r->w).\n")
def fmtstats(path):
    G=pd.DataFrame([json.loads(l) for l in open(path)])
    G['f']=G.response.map(lambda r: '+'.join(sorted(set(fmt(v) for v in (ans_vals(r) or [])))) or '-')
    return G
for s in ['original','s1','s2','s3','s4']:
    G=fmtstats(f'{W}/gen_3_{s}.jsonl'); print(s, G.f.value_counts().to_dict())
```
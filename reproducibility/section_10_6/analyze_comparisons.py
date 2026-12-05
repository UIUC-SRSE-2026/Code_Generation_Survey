#!/usr/bin/env python3
"""Structured quantitative synthesis for Section 10.6.

Input : comparisons.csv -- every quantitative comparison the survey cites,
        one row per reported comparison, with its provenance.
Output: results/*.csv and a printed summary.

Design note. This script does NOT pool effect sizes across studies. The rows
are not exchangeable: base models, training corpora, decoding budgets, serving
stacks and benchmark versions differ, and most rows carry no dispersion
estimate. Pooling them would produce a number with no referent. What the
script does instead is (a) count how the evidence distributes across
comparability classes, (b) report within-study effect sizes separately,
(c) test whether the sign of the cross-paradigm effect is stable within a
single study, and (d) compare each reported margin against the sampling
uncertainty of the benchmark it was measured on.

Run: python3 analyze_comparisons.py
"""
import csv, math, os, statistics as st
from collections import defaultdict, Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(HERE, 'results')
os.makedirs(OUT, exist_ok=True)

# Benchmark sizes used for the sampling-uncertainty floor. Only benchmarks
# whose problem count is stated in the manuscript are listed; anything absent
# is reported as unknown rather than assumed.
BENCH_N = {
    'HumanEval': 164,              # stated in main.tex (Section 9.6 and 10.5)
    'HumanEval-X C++': 164,        # same 164 problems, C++ split
}

def fnum(s):
    s = (s or '').strip()
    if not s: return None
    try: return float(s)
    except ValueError: return None

rows = []
with open(os.path.join(HERE, 'comparisons.csv'), newline='', encoding='utf-8') as fh:
    for r in csv.DictReader(fh):
        r['baseline_value'] = fnum(r['baseline_value'])
        r['treatment_value'] = fnum(r['treatment_value'])
        r['delta_pp'] = fnum(r['delta_pp'])
        rows.append(r)

print('rows: %d' % len(rows))

# ---------------------------------------------------------------- (a) counts
grid = defaultdict(Counter)
for r in rows: grid[r['contrast_type']][r['comparability']] += 1
with open(os.path.join(OUT, 'comparability_by_contrast.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['contrast_type','direct','partial','non','total'])
    print('\n== comparability by contrast type ==')
    print('%-20s %7s %8s %5s %6s' % ('contrast','direct','partial','non','total'))
    for k in ('cross_paradigm','diffusion_internal','ar_internal','survey_derived','non_code'):
        c = grid.get(k, Counter())
        tot = sum(c.values())
        if not tot: continue
        w.writerow([k, c['direct'], c['partial'], c['non'], tot])
        print('%-20s %7d %8d %5d %6d' % (k, c['direct'], c['partial'], c['non'], tot))
    allc = Counter()
    for c in grid.values(): allc.update(c)
    tot = sum(allc.values())
    w.writerow(['ALL', allc['direct'], allc['partial'], allc['non'], tot])
    print('%-20s %7d %8d %5d %6d' % ('ALL', allc['direct'], allc['partial'], allc['non'], tot))

cp = [r for r in rows if r['contrast_type'] == 'cross_paradigm']
cp_tot = len(cp)
cp_not_direct = sum(1 for r in cp if r['comparability'] != 'direct')
print('\ncross-paradigm comparisons: %d; not directly comparable: %d (%.0f%%)'
      % (cp_tot, cp_not_direct, 100.0*cp_not_direct/cp_tot))

# ------------------------------------------- (b) within-study effect sizes
cpd = [r for r in cp if r['comparability'] == 'direct' and r['delta_pp'] is not None]
d = sorted(r['delta_pp'] for r in cpd)
print('\n== cross-paradigm, directly comparable, delta in pp (n=%d) ==' % len(d))
print('values: %s' % ', '.join('%+.2f' % x for x in d))
print('median %+.2f   mean %+.2f   min %+.2f   max %+.2f   range %.2f'
      % (st.median(d), st.fmean(d), min(d), max(d), max(d)-min(d)))
print('favouring diffusion: %d of %d' % (sum(1 for x in d if x > 0), len(d)))
with open(os.path.join(OUT, 'cross_paradigm_direct.csv'), 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['id','source_key','benchmark','metric','baseline','treatment','delta_pp'])
    for r in sorted(cpd, key=lambda r: r['delta_pp']):
        w.writerow([r['id'],r['source_key'],r['benchmark'],r['metric'],
                    r['baseline_label'],r['treatment_label'],'%+.2f'%r['delta_pp']])

# ------------------------------------- (c) within-study sign stability
print('\n== within-study sign stability (cross-paradigm) ==')
bykey = defaultdict(list)
for r in cp:
    if r['delta_pp'] is not None: bykey[r['source_key']].append(r)
multi = {k: v for k, v in bykey.items() if len(v) > 1}
incons = []
with open(os.path.join(OUT, 'sign_stability.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['source_key','n_comparisons','signs','inconsistent','detail'])
    for k, v in sorted(multi.items()):
        signs = {(1 if r['delta_pp'] > 0 else -1) for r in v}
        bad = len(signs) > 1
        detail = '; '.join('%s %s %+.2f' % (r['benchmark'], r['metric'], r['delta_pp']) for r in v)
        w.writerow([k, len(v), 'mixed' if bad else ('positive' if 1 in signs else 'negative'), bad, detail])
        print('  %-34s n=%d  %s' % (k, len(v), 'SIGN FLIPS' if bad else 'consistent'))
        print('      %s' % detail)
        if bad: incons.append(k)
print('studies with >1 cross-paradigm comparison: %d; of these, sign flips within the study: %d'
      % (len(multi), len(incons)))

# --------------------------- (d) sampling-uncertainty floor per benchmark
print('\n== reported margin against benchmark sampling uncertainty ==')
print('Unpaired normal-approximation 95%% half-width, H = 1.96*sqrt(p1(1-p1)/n + p2(1-p2)/n).')
print('Both conditions are scored on the same problems, so the paired half-width is')
print('smaller and depends on the discordance rate, which the papers do not report.')
print('H is therefore an upper bound on the sampling uncertainty, and a margin below')
print('H cannot be separated from benchmark sampling without per-problem outcomes.')
flagged = []
with open(os.path.join(OUT, 'sampling_floor.csv'), 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['id','source_key','benchmark','n','p1','p2','delta_pp','half_width_pp','below_floor'])
    for r in rows:
        n = BENCH_N.get(r['benchmark'])
        p1, p2 = r['baseline_value'], r['treatment_value']
        if not n or p1 is None or p2 is None or r['metric'] not in (
                'pass@1','functional@1','all-of-3 accuracy','accuracy','passes','compiles'):
            continue
        a, b = p1/100.0, p2/100.0
        H = 1.96*math.sqrt(a*(1-a)/n + b*(1-b)/n)*100.0
        delta = r['delta_pp'] if r['delta_pp'] is not None else (p2-p1)
        below = abs(delta) < H
        w.writerow([r['id'],r['source_key'],r['benchmark'],n,'%.1f'%p1,'%.1f'%p2,
                    '%+.2f'%delta,'%.2f'%H, below])
        print('  id%-3s %-28s n=%-4d delta %+7.2f   H=%5.2f  %s'
              % (r['id'], r['source_key'][:28], n, delta, H, 'BELOW FLOOR' if below else ''))
        if below: flagged.append(r['id'])
print('comparisons testable against a stated benchmark size: %d; below the floor: %d'
      % (sum(1 for _ in open(os.path.join(OUT,'sampling_floor.csv')))-1, len(flagged)))

# ------------------------------------------------- benchmark concentration
print('\n== benchmark concentration ==')
bc = Counter(r['benchmark'] for r in rows if r['contrast_type'] != 'non_code')
with open(os.path.join(OUT, 'benchmark_concentration.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['benchmark','n_comparisons'])
    for k, v in bc.most_common():
        w.writerow([k, v]); print('  %-44s %d' % (k, v))
he_mbpp = sum(v for k, v in bc.items() if k in ('HumanEval','MBPP','HumanEval-X C++'))
print('HumanEval / HumanEval-X C++ / MBPP share: %d of %d code comparisons (%.0f%%)'
      % (he_mbpp, sum(bc.values()), 100.0*he_mbpp/sum(bc.values())))

print('\n== dispersion ==')
print('Rows carrying an interval or a dispersion estimate: %d of %d.'
      % (sum(1 for r in rows if 'bootstrap' in (r['note'] or '') or '±' in (r['note'] or '')), len(rows)))
print('(The survey\'s own re-analysis is the only source of a confidence interval here.)')
print('\nwrote %s' % OUT)

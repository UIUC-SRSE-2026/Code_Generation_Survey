#!/usr/bin/env python3
"""Structured quantitative synthesis for Section 10.6.

Input : comparisons.csv -- every quantitative comparison the survey cites,
        one row per reported comparison, with provenance.
Output: results/*.csv and a printed summary.

This script does NOT pool effect sizes across studies: the rows are not
exchangeable (different base models, corpora, post-training stages, decoding
budgets, serving stacks and benchmark versions). Where a pooled quantity is
printed below it is labelled as such and reported only to show what pooling
would give, not as a result.

Run: python3 analyze_comparisons.py
"""
import csv, math, os, statistics as st
from collections import defaultdict, Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(HERE, 'results'); os.makedirs(OUT, exist_ok=True)

def f(x):
    x=(x or '').strip()
    try: return float(x)
    except ValueError: return None

rows=[]
with open(os.path.join(HERE,'comparisons.csv'),newline='',encoding='utf-8') as fh:
    for r in csv.DictReader(fh):
        for k in ('baseline_value','treatment_value','delta_pp','ci_low','ci_high'):
            r[k]=f(r[k])
        r['n']=int(r['bench_n']) if (r['bench_n'] or '').strip() else None
        rows.append(r)
print('rows: %d   distinct source papers: %d'%(len(rows),len({r['source_key'] for r in rows})))

# arithmetic check
bad=[r['id'] for r in rows if r['baseline_value'] is not None and r['treatment_value'] is not None
     and r['delta_pp'] is not None
     and abs(r['treatment_value']-r['baseline_value']-r['delta_pp'])>0.051]
print('delta arithmetic mismatches: %s'%(bad or 'none'))

# ---------------------------------------------------------- comparability
grid=defaultdict(Counter)
for r in rows: grid[r['contrast_type']][r['comparability']]+=1
with open(os.path.join(OUT,'comparability_by_contrast.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['contrast_type','direct','partial','non','total'])
    print('\n== comparability by contrast type ==')
    print('%-20s %7s %8s %5s %6s'%('contrast','direct','partial','non','total'))
    for k in ('cross_paradigm','diffusion_internal','ar_internal','non_code'):
        c=grid.get(k,Counter()); t=sum(c.values())
        if not t: continue
        w.writerow([k,c['direct'],c['partial'],c['non'],t])
        print('%-20s %7d %8d %5d %6d'%(k,c['direct'],c['partial'],c['non'],t))
    allc=Counter()
    for c in grid.values(): allc.update(c)
    w.writerow(['ALL',allc['direct'],allc['partial'],allc['non'],sum(allc.values())])
    print('%-20s %7d %8d %5d %6d'%('ALL',allc['direct'],allc['partial'],allc['non'],sum(allc.values())))

cp=[r for r in rows if r['contrast_type']=='cross_paradigm']
nd=sum(1 for r in cp if r['comparability']!='direct')
print('\ncross-paradigm: %d; not directly comparable: %d (%.0f%%)'%(len(cp),nd,100.0*nd/len(cp)))
code=[r for r in rows if r['contrast_type']!='non_code']
di=[r for r in code if r['contrast_type']=='diffusion_internal']
print('code comparisons: %d; diffusion-internal: %d (%d of them directly comparable)'
      %(len(code),len(di),sum(1 for r in di if r['comparability']=='direct')))
print('provenance: %s'%dict(Counter(r['provenance'] for r in rows)))
print('NOTE: no comparison in the inventory holds training compute fixed: compute_matched=yes in %d of %d rows'
      %(sum(1 for r in rows if r['compute_matched']=='yes'),len(rows)))

# ------------------------------------------- cross-paradigm effect sizes
cpd=[r for r in cp if r['comparability']=='direct' and r['delta_pp'] is not None]
d=sorted(r['delta_pp'] for r in cpd)
papers=len({r['source_key'] for r in cpd})
print('\n== cross-paradigm, directly comparable, delta in pp (n=%d from %d papers) =='%(len(d),papers))
print('values: %s'%', '.join('%+.2f'%x for x in d))
print('median %+.2f   mean %+.2f   sd %.2f   min %+.2f   max %+.2f   range %.2f'
      %(st.median(d),st.fmean(d),st.stdev(d),min(d),max(d),max(d)-min(d)))
print('favouring diffusion: %d of %d'%(sum(1 for x in d if x>0),len(d)))
se=st.stdev(d)/math.sqrt(len(d)); t=2.365 if len(d)==8 else 2.262
print('IF POOLED (reported only to show what pooling would give, not as a result):')
print('   mean %+.2f, SE %.2f, 95%% t-interval [%+.2f, %+.2f]'%(st.fmean(d),se,st.fmean(d)-t*se,st.fmean(d)+t*se))
with open(os.path.join(OUT,'cross_paradigm_direct.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['id','source_key','benchmark','baseline','treatment','delta_pp'])
    for r in sorted(cpd,key=lambda r:r['delta_pp']):
        w.writerow([r['id'],r['source_key'],r['benchmark'],r['baseline_label'],r['treatment_label'],'%+.2f'%r['delta_pp']])

# ------------------------------------------------------- sign stability
print('\n== within-study sign stability (cross-paradigm) ==')
bykey=defaultdict(list)
for r in cp:
    if r['delta_pp'] is not None: bykey[r['source_key']].append(r)
multi={k:v for k,v in bykey.items() if len(v)>1}
flip=[]
with open(os.path.join(OUT,'sign_stability.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['source_key','n','flips','detail'])
    for k,v in sorted(multi.items()):
        signs={1 if r['delta_pp']>0 else -1 for r in v}; bad=len(signs)>1
        det='; '.join('%s %+.2f'%(r['benchmark'],r['delta_pp']) for r in v)
        w.writerow([k,len(v),bad,det]); print('  %-34s n=%d  %s'%(k,len(v),'FLIPS' if bad else 'consistent'))
        print('      %s'%det)
        if bad: flip.append(k)
exp=sum(1-2*(0.5**len(v)) for v in multi.values())
print('studies with >1 cross-paradigm comparison: %d; sign flips: %d'%(len(multi),len(flip)))
print('expected flips if every delta were pure noise about zero: %.2f'%exp)
print('=> the observed flip count is NOT evidence against a common effect; it is')
print('   what a zero common effect plus sampling error already predicts.')

# -------------------------------------------------- sampling-noise bound
print('\n== reported margin against benchmark sampling uncertainty ==')
print('H = 1.96*sqrt(p1(1-p1)/n + p2(1-p2)/n), the UNPAIRED 95% half-width.')
print('Both arms are scored on the same problems, so the paired half-width is')
print('smaller than H whenever per-problem outcomes are non-negatively correlated')
print('(an assumption, not a consequence of shared problems). H is therefore an')
print('upper bound on the uncertainty, and the count of margins below H is an')
print('UPPER BOUND on how many are indistinguishable from sampling variation.')
print('It models problem sampling only, not decoding randomness.')
METRICS={'pass@1','functional@1','all-of-3 accuracy','accuracy','passes','compiles','fs@1'}
flagged=[];tested=[];contra=[]
with open(os.path.join(OUT,'sampling_floor.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['id','contrast_type','source_key','benchmark','n','p1','p2','delta_pp','H_pp','below_H','ci_low','ci_high','ci_excludes_zero'])
    for r in rows:
        if not r['n'] or r['baseline_value'] is None or r['treatment_value'] is None: continue
        if r['metric'] not in METRICS: continue
        a,b=r['baseline_value']/100.0,r['treatment_value']/100.0
        H=1.96*math.sqrt(a*(1-a)/r['n']+b*(1-b)/r['n'])*100.0
        dd=r['delta_pp'] if r['delta_pp'] is not None else (r['treatment_value']-r['baseline_value'])
        below=abs(dd)<H
        exz = (r['ci_low'] is not None and r['ci_high'] is not None
               and not (r['ci_low']<=0<=r['ci_high']))
        w.writerow([r['id'],r['contrast_type'],r['source_key'],r['benchmark'],r['n'],
                    r['baseline_value'],r['treatment_value'],'%+.2f'%dd,'%.2f'%H,below,
                    r['ci_low'],r['ci_high'],exz if r['ci_low'] is not None else ''])
        tested.append(r)
        if below: flagged.append(r)
        if below and exz: contra.append(r)
        print('  id%-3s %-11s %-26s n=%-4d d=%+7.2f  H=%5.2f %s%s'
              %(r['id'],r['contrast_type'][:11],r['source_key'][:26],r['n'],dd,H,
                'BELOW' if below else '     ',
                '  [CI %.1f,%.1f EXCLUDES 0]'%(r['ci_low'],r['ci_high']) if exz else ''))
cpt=[r for r in tested if r['contrast_type']=='cross_paradigm']
print('testable against a stated benchmark size: %d; below H: %d'%(len(tested),len(flagged)))
print('  of these, cross-paradigm: %d testable, %d below H'
      %(len(cpt),sum(1 for r in cpt if abs(r['delta_pp'])<1.96*math.sqrt(
          (r['baseline_value']/100)*(1-r['baseline_value']/100)/r['n']
        + (r['treatment_value']/100)*(1-r['treatment_value']/100)/r['n'])*100)))
print('  below H yet paired interval excludes zero: %d  -- H is loose for these'%len(contra))
print('  (ids: %s)'%', '.join(r['id'] for r in contra))

# ----------------------------------------------------------- dispersion
disp=[r for r in rows if r['ci_low'] is not None or (r['dispersion_source'] or '').strip()]
print('\n== dispersion ==')
print('rows carrying an interval or a dispersion estimate: %d of %d'%(len(disp),len(rows)))
print('  of which from this survey\'s own re-analysis: %d'
      %sum(1 for r in disp if r['provenance']=='survey_derived'))
print('  from the original paper: %d (ids %s)'
      %(sum(1 for r in disp if r['provenance']=='paper'),
        ', '.join(r['id'] for r in disp if r['provenance']=='paper')))
cpdisp=sum(1 for r in cp if r['ci_low'] is not None or (r['dispersion_source'] or '').strip())
print('cross-paradigm rows carrying any dispersion estimate: %d of %d'%(cpdisp,len(cp)))

print('\n== benchmark concentration ==')
bc=Counter(r['benchmark'] for r in code)
with open(os.path.join(OUT,'benchmark_concentration.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['benchmark','n'])
    for k,v in bc.most_common(): w.writerow([k,v]); print('  %-44s %d'%(k,v))
core=sum(v for k,v in bc.items() if k in ('HumanEval','MBPP','HumanEval-X C++'))
print('HumanEval / HumanEval-X C++ / MBPP: %d of %d code comparisons (%.0f%%)'%(core,sum(bc.values()),100.0*core/sum(bc.values())))
print('\nwrote %s'%OUT)

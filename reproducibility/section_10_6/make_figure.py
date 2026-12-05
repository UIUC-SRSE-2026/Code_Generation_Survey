#!/usr/bin/env python3
"""Forest plot of individual cross-paradigm effect sizes for Section 10.6.

Deliberately has NO pooled summary estimate: the studies are not exchangeable
(see README). Grayscale-safe by construction -- identity is carried by vertical
position and by marker fill, never by hue, so the figure survives black-and-white
printing and any form of colour-vision deficiency.
"""
import csv, math, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
BENCH_N = {'HumanEval': 164, 'HumanEval-X C++': 164}

rows = []
with open(os.path.join(HERE, 'comparisons.csv'), newline='', encoding='utf-8') as fh:
    for r in csv.DictReader(fh):
        if r['contrast_type'] != 'cross_paradigm': continue
        try: d = float(r['delta_pp'])
        except (TypeError, ValueError): continue
        try: p1, p2 = float(r['baseline_value']), float(r['treatment_value'])
        except (TypeError, ValueError): p1 = p2 = None
        n = BENCH_N.get(r['benchmark'])
        H = None
        if n and p1 is not None:
            a, b = p1/100.0, p2/100.0
            H = 1.96*math.sqrt(a*(1-a)/n + b*(1-b)/n)*100.0
        rows.append(dict(key=r['source_key'], bench=r['benchmark'], d=d,
                         comp=r['comparability'], H=H, rid=r['id']))

SHORT = {'ChengETAL2025SDAR':'SDAR','LiETAL2025ReFusion':'ReFusion',
         'wu2026dreamon':'DreamOn','FanETAL2026StableDiffCoder':'Stable-DiffCoder',
         'ZhuETAL2026FLARE':'FLARE','GuptaETAL2026SpeculativeRefinement':'Spec. Refinement',
         'refusion2025':'ReFusion (speed)'}
# distinguish the two Stable-DiffCoder rows by their autoregressive baseline
BASE = {'8':' vs Seed-Coder','11':' vs Qwen2.5-Coder',
        '1':' 2B','2':' 2B','3':' 30B-A3B','4':' 30B-A3B'}
order = {'direct':0,'partial':1,'non':2}
rows.sort(key=lambda r:(order[r['comp']], r['d']))

plt.rcParams.update({'font.family':'serif','font.serif':['Times New Roman','DejaVu Serif'],
                     'font.size':8.5,'axes.linewidth':0.6,
                     'xtick.major.width':0.6,'ytick.major.width':0.0})
fig, ax = plt.subplots(figsize=(6.6, 4.3))
INK = '#1a1a1a'; MUTED = '#8a8a8a'; BAND = '#d9d9d9'

for i, r in enumerate(rows):
    y = len(rows)-1-i
    if r['H'] is not None:
        ax.plot([-r['H'], r['H']], [y, y], color=BAND, lw=5, solid_capstyle='butt',
                zorder=1)
    filled = r['comp'] == 'direct'
    ax.plot([r['d']], [y], marker='o', ms=5.5, mfc=(INK if filled else 'white'),
            mec=INK, mew=1.0, zorder=3, clip_on=False)
    ax.annotate('%+.1f' % r['d'], (r['d'], y), textcoords='offset points',
                xytext=(0, 7), ha='center', fontsize=7, color=INK, zorder=4)

ax.axvline(0, color=INK, lw=0.8, zorder=2)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels(['%s%s, %s' % (SHORT.get(r['key'], r['key']),
                                  BASE.get(r['rid'], ''), r['bench'])
                    for r in reversed(rows)], fontsize=7.5)
ax.set_xlabel('Difference in pass@1, diffusion minus autoregressive '
              '(percentage points)', fontsize=8)
ax.set_xlim(-50, 20)
ax.set_ylim(-0.7, len(rows)-0.3)
ax.grid(axis='x', color='#eeeeee', lw=0.5, zorder=0)
ax.set_axisbelow(True)
for s in ('top','right','left'): ax.spines[s].set_visible(False)
ax.tick_params(axis='y', length=0)

handles = [Line2D([],[],marker='o',ms=5.5,mfc=INK,mec=INK,mew=1.0,ls='none',
                  label='Directly comparable'),
           Line2D([],[],marker='o',ms=5.5,mfc='white',mec=INK,mew=1.0,ls='none',
                  label='Partially or non-comparable'),
           Line2D([],[],color=BAND,lw=5,label='Conservative 95% sampling bound '
                  '(benchmarks with a stated problem count)')]
ax.legend(handles=handles, loc='lower center', bbox_to_anchor=(0.5, 1.01),
          ncol=1, frameon=False, fontsize=7, handletextpad=0.6, borderaxespad=0.0)
fig.tight_layout()
for ext in ('pdf','png'):
    fig.savefig(os.path.join(HERE,'results','forest_cross_paradigm.'+ext),
                dpi=300, bbox_inches='tight')
print('wrote results/forest_cross_paradigm.pdf and .png (%d comparisons)' % len(rows))

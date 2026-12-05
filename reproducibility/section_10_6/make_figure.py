#!/usr/bin/env python3
"""Forest plot of individual cross-paradigm effect sizes for Section 10.6.

No pooled summary estimate: the studies are not exchangeable (see README).

A note on the uncertainty rendering. No cross-paradigm comparison in the
corpus reports dispersion, so there are no per-study confidence intervals to
draw. An earlier version drew the +/-H sampling bound as a bar through each
marker, which reads as a confidence interval centred on the estimate and is
wrong twice over: the band is a null region, not an interval, and it was
absent on rows whose benchmark size is unstated, making those look precise.
The bound is therefore drawn once, as a shaded region about zero, and rows
whose benchmark size is unstated are marked.

Grayscale-safe: identity is carried by vertical position and marker fill.
"""
import csv, math, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

HERE=os.path.dirname(os.path.abspath(__file__))
rows=[]
with open(os.path.join(HERE,'comparisons.csv'),newline='',encoding='utf-8') as fh:
    for r in csv.DictReader(fh):
        if r['contrast_type']!='cross_paradigm': continue
        try: d=float(r['delta_pp'])
        except (TypeError,ValueError): continue
        n=int(r['bench_n']) if r['bench_n'].strip() else None
        rows.append(dict(key=r['source_key'],bench=r['benchmark'],d=d,
                         comp=r['comparability'],n=n,rid=r['id']))

SHORT={'ChengETAL2025SDAR':'SDAR','LiETAL2026ReFusion':'ReFusion','WuETAL2026DreamOn':'DreamOn',
       'FanETAL2026StableDiffCoder':'Stable-DiffCoder','ZhuETAL2026FLARE':'FLARE',
       'GuptaETAL2026SpeculativeRefinement':'Spec. Refinement','ShaoETAL2026CDC':'CDC'}
EXTRA={'1':' 2B','2':' 2B','3':' 30B-A3B','4':' 30B-A3B',
       '8':' vs Seed-Coder','9':' vs Seed-Coder','12':' vs Qwen2.5-Coder'}
order={'direct':0,'partial':1,'non':2}
rows.sort(key=lambda r:(order[r['comp']],r['d']))

# one representative null band: H at the modal benchmark size, p near one half
NMODE=164
H=1.96*math.sqrt(2*0.25/NMODE)*100.0

plt.rcParams.update({'font.family':'serif','font.serif':['Times New Roman','DejaVu Serif'],
                     'font.size':8.5,'axes.linewidth':0.6,
                     'xtick.major.width':0.6,'ytick.major.width':0.0})
fig,ax=plt.subplots(figsize=(6.6,4.6))
INK='#1a1a1a'; BAND='#e4e4e4'

ax.axvspan(-H,H,color=BAND,zorder=0)
ax.axvline(0,color=INK,lw=0.8,zorder=2)
for i,r in enumerate(rows):
    y=len(rows)-1-i
    filled = r['comp']=='direct'
    ax.plot([r['d']],[y],marker='o',ms=5.5,mfc=(INK if filled else 'white'),
            mec=INK,mew=1.0,zorder=3,clip_on=False)
    lab='%+.1f'%r['d'] + ('' if r['n'] else r'$^{\dagger}$')
    ax.annotate(lab,(r['d'],y),textcoords='offset points',xytext=(0,7),
                ha='center',fontsize=7,color=INK,zorder=4)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels(['%s%s, %s'%(SHORT.get(r['key'],r['key']),EXTRA.get(r['rid'],''),r['bench'])
                    for r in reversed(rows)],fontsize=7.5)
ax.set_xlabel('Diffusion or hybrid minus autoregressive (percentage points)',fontsize=8)
ax.set_xlim(-50,20); ax.set_ylim(-0.7,len(rows)-0.3)
ax.grid(axis='x',color='#f3f3f3',lw=0.5,zorder=0); ax.set_axisbelow(True)
for sp in ('top','right','left'): ax.spines[sp].set_visible(False)
ax.tick_params(axis='y',length=0)
handles=[Line2D([],[],marker='o',ms=5.5,mfc=INK,mec=INK,mew=1.0,ls='none',label='Directly comparable'),
         Line2D([],[],marker='o',ms=5.5,mfc='white',mec=INK,mew=1.0,ls='none',label='Partially or non-comparable'),
         Patch(facecolor=BAND,edgecolor='none',
               label=r'$\pm H$ at $n=164$, $p\approx0.5$: an upper bound on sampling noise, not an interval'),
         Line2D([],[],marker='',ls='none',label=r'$\dagger$ benchmark size not stated in the literature')]
ax.legend(handles=handles,loc='lower center',bbox_to_anchor=(0.5,1.01),
          frameon=False,fontsize=7,handletextpad=0.6,borderaxespad=0.0)
fig.tight_layout()
for ext in ('pdf','png'):
    fig.savefig(os.path.join(HERE,'results','forest_cross_paradigm.'+ext),dpi=300,bbox_inches='tight')
print('wrote forest plot: %d comparisons, H=%.2f pp at n=%d'%(len(rows),H,NMODE))

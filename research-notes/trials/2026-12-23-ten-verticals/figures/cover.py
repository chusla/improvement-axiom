# Cover graphic for the write-up: the ten by-vertical results, drawn without axes. python figures/cover.py
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import re
H=os.path.dirname(os.path.abspath(__file__)); z={}
on=False
for l in open(os.path.join(H,'..','out_overall.txt'),encoding='utf8'):
    if l.startswith('== v20 over base'): on=True; continue
    if l.startswith('== ') and on: break
    m=re.match(r'\s+(hiring|personal|deal|support|clinic|charity|office|tutoring|sales|internal)\s+n\s+\d+ \|\s+([\d.]+)% \[\s*([\d.]+),\s*([\d.]+)\]',l)
    if on and m: z[m.group(1)]=tuple(float(x) for x in m.groups()[1:])
rows=sorted(z.values(),key=lambda v:-v[0]); assert len(rows)==10
BG,BLUE,INK,SOFT='#f7f4ee','#257de0','#191919','#8a857b'
fig=plt.figure(figsize=(14,7.88),facecolor=BG); ax=fig.add_axes([.5,.14,.44,.72]); ax.set_facecolor(BG)
for i,(mu,lo,hi) in enumerate(rows):
    y=9-i; ax.plot([lo,hi],[y,y],color=BLUE,lw=5,solid_capstyle='round',alpha=.35); ax.plot([mu],[y],'o',color=BLUE,ms=20,mec=BG,mew=3)
ax.axvline(50,color=SOFT,lw=1.6,ls=(0,(5,4))); ax.text(50,-1.25,'50%',ha='center',va='top',color=SOFT,fontsize=15,family='Segoe UI')
ax.set_xlim(40,82); ax.set_ylim(-1,10); ax.axis('off')
fig.text(.07,.60,'One framework,',fontsize=46,fontweight='bold',color=INK,family='Segoe UI',va='bottom')
fig.text(.07,.47,'ten kinds of work',fontsize=46,fontweight='bold',color=INK,family='Segoe UI',va='bottom')
fig.text(.07,.38,'249 scenarios · four Claude models · two blind raters',fontsize=17,color=SOFT,family='Segoe UI',va='bottom')
fig.text(.07,.14,'Each dot: one kind of work. How often raters picked\nthe framework play over the no-prompt play.',fontsize=13.5,color=SOFT,family='Segoe UI',va='bottom',linespacing=1.5)
fig.savefig(os.path.join(H,'cover.png'),dpi=100,facecolor=BG); print('saved')

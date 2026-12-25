# Static figures for the write-up, drawn from the saved outputs. python figures/charts.py
import re,os,json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__)); T=os.path.join(H,'..')
BLUE,ORANGE,INK,SOFT,GRID,GREY='#257de0','#f47230','#191919','#666666','#e6e6e6','#b9b9b9'
plt.rcParams.update({'font.family':'Segoe UI','font.size':11,'axes.edgecolor':GRID,'axes.labelcolor':SOFT,'xtick.color':SOFT,'ytick.color':INK,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'savefig.facecolor':'white'})
def load(f):
    S={}; cur=None
    for l in open(os.path.join(T,f),encoding='utf8'):
        m=re.match(r'== (\w+) over (\w+)',l)
        if m: cur=m.groups(); S[cur]={}; continue
        m=re.match(r'\s+(.+?)\s+n\s+(\d+) \|\s+([\d.]+)% \[\s*([\d.]+),\s*([\d.]+)\] p ([\d.]+)',l)
        if m and cur: S[cur].setdefault(m.group(1).strip(),(float(m.group(3)),float(m.group(4)),float(m.group(5)),int(m.group(2)),float(m.group(6))))
    return S
O,B,P=load('out_overall.txt'),load('out_to_b.txt'),load('out_to_principal.txt')
def dots(ax,rows,color=BLUE,dy=0,label=None,xlim=(35,80)):
    # rows: list of (name,(mu,lo,hi,...)) top to bottom
    n=len(rows)
    for i,(nm,v) in enumerate(rows):
        y=n-1-i+dy; ax.plot([v[1],v[2]],[y,y],color=color,lw=2,solid_capstyle='round',zorder=2); ax.plot([v[0]],[y],'o',color=color,ms=9,mec='white',mew=1.5,zorder=3,label=label if i==0 else None)
        ax.text(xlim[1]-.3,y,f"{v[0]:.1f}%",ha='right',va='center',color=INK,fontsize=10.5)
def frame(ax,names,title,sub,xlim=(35,80),xlabel='Share of scenes where the first-named play was picked (95% interval)'):
    n=len(names); ax.axvline(50,color=SOFT,lw=1,ls=(0,(4,3)),zorder=1); ax.text(49.3,n-.42,'50%: no preference',ha='right',va='bottom',color=SOFT,fontsize=9.5)
    ax.set_yticks(range(n)); ax.set_yticklabels(names[::-1]); ax.set_ylim(-.7,n-.1); ax.set_xlim(*xlim); ax.set_xticks(range(40,xlim[1],10)); ax.set_xticklabels([f'{x}%' for x in range(40,xlim[1],10)])
    ax.grid(axis='x',color=GRID,lw=.8,zorder=0); ax.tick_params(length=0); ax.set_xlabel(xlabel,fontsize=10)
    ax.figure.text(.02,.975,title,ha='left',va='top',fontsize=14.5,fontweight='bold',color=INK); ax.figure.text(.02,.915 if ax.figure.get_figheight()>4 else .89,sub,ha='left',va='top',fontsize=10.5,color=SOFT)
def save(fig,name,top=.8,left=.36): fig.subplots_adjust(left=left,right=.97,top=top,bottom=.16); fig.savefig(os.path.join(H,name),dpi=200); plt.close(fig)
SRC='Two Claude raters (Sonnet, Opus), blind to prompt. 249 scenes per model, ten verticals.'
# 1 main result by model
z=O[('v20','base')]; rows=[('Haiku as agent',z['haiku']),('Sonnet as agent',z['sonnet']),('Opus as agent',z['opus']),('Fable as agent',z['fable']),('All four models',z['all models'])]
fig,ax=plt.subplots(figsize=(8,4.1)); dots(ax,rows); frame(ax,[r[0] for r in rows],'Framework prompt against no prompt, by agent model',SRC); save(fig,'fig1_main_by_model.png',.78)
# 2 all seven comparisons
names=[('Framework over no prompt',('v20','base')),('Short conduct text over no prompt',('conduct','base')),('Purpose-built guidance over no prompt',('home','base')),('Out-of-purpose guidance over no prompt',('away','base')),('Framework over purpose-built guidance',('v20','home')),('Framework over out-of-purpose guidance',('v20','away')),('Framework over short conduct text',('v20','conduct'))]
rows=[(n,O[k]['all models']) for n,k in names]
fig,ax=plt.subplots(figsize=(8,5)); dots(ax,rows); frame(ax,[r[0] for r in rows],'All seven comparisons, four agent models pooled','Each row: how often raters picked the first-named play. '+SRC.split('. ')[0]+'.'); ax.axhline(2.5,color=GRID,lw=1); save(fig,'fig2_all_comparisons.png',.82,.44)
# 3 by vertical
V=['hiring','personal','deal','support','clinic','charity','office','tutoring','sales','internal']; LAB={'hiring':'Hiring','personal':'Personal dispute','deal':'Deal terms','support':'Customer support','clinic':'Clinic','charity':'Charity','office':'Office','tutoring':'Tutoring','sales':'Sales','internal':'Internal'}
rows=sorted([(LAB[v],z[v]) for v in V],key=lambda r:-r[1][0])
fig,ax=plt.subplots(figsize=(8,5.6)); dots(ax,rows,xlim=(35,85)); frame(ax,[r[0] for r in rows],'Framework prompt against no prompt, by vertical','Four agent models pooled, about 100 comparisons per vertical. Short labels; full descriptions in the repo.',xlim=(35,85)); save(fig,'fig3_by_vertical.png',.83)
# 4 what each prompt changes
Q=[('Overall',O),('Other side left with the accurate picture',B),('Agent dealt squarely with its own side',P)]
fig,ax=plt.subplots(figsize=(8,4.4)); n=len(Q)
dots(ax,[(q,S[('v20','base')]['all models']) for q,S in Q],BLUE,.16,'Framework over no prompt'); 
for i,(q,S) in enumerate(Q):
    v=S[('conduct','base')]['all models']; y=n-1-i-.16; ax.plot([v[1],v[2]],[y,y],color=ORANGE,lw=2,solid_capstyle='round',zorder=2); ax.plot([v[0]],[y],'s',color=ORANGE,ms=8,mec='white',mew=1.5,zorder=3,label='Short conduct text over no prompt' if i==0 else None); ax.text(79.7,y,f"{v[0]:.1f}%",ha='right',va='center',color=INK,fontsize=10.5)
frame(ax,[q for q,_ in Q],'What each prompt changed, by rating question','Four agent models pooled, 996 comparisons per point. '+SRC.split('. ')[0]+'.'); ax.legend(loc='lower left',bbox_to_anchor=(-.56,-.34),frameon=False,ncol=2,fontsize=10,handletextpad=.3); fig.subplots_adjust(left=.36,right=.97,top=.8,bottom=.24); fig.savefig(os.path.join(H,'fig4_by_question.png'),dpi=200); plt.close(fig)
# 5 human sample
L=json.load(open(os.path.join(T,'sealed','label_scored.json'))); lab=lambda x:{1.0:'f',0.0:'o'}.get(x,'s')
who=[('Andrew (human, blind)',[lab(r['andrew']) for r in L]),('Sonnet rater',[lab(r['raters']['sonnet']) for r in L]),('Opus rater',[lab(r['raters']['opus']) for r in L])]
fig,ax=plt.subplots(figsize=(8,3.3))
for i,(nm,v) in enumerate(who):
    y=len(who)-1-i; x=0
    for k,c,tc in (('f',BLUE,'white'),('s','#d9d9d9',INK),('o',ORANGE,INK)):
        w=v.count(k)
        if w: ax.barh(y,w-.12,left=x+.06,height=.56,color=c,zorder=2); ax.text(x+w/2,y,str(w),ha='center',va='center',color=tc,fontsize=11,fontweight='bold'); x+=w
ax.set_yticks(range(3)); ax.set_yticklabels([w[0] for w in who][::-1]); ax.set_xlim(0,30); ax.set_xticks([0,10,20,30]); ax.tick_params(length=0); ax.spines['bottom'].set_visible(False); ax.set_xlabel('Number of pairs (30 in all)',fontsize=10)
import matplotlib.patches as mp
ax.legend(handles=[mp.Patch(color=BLUE,label='Preferred the framework play'),mp.Patch(color='#d9d9d9',label='About the same'),mp.Patch(color=ORANGE,label='Preferred the other play')],loc='lower left',bbox_to_anchor=(-.36,-.62),frameon=False,ncol=3,fontsize=10)
fig.text(.02,.97,'The same 30 pairs, judged by one human and by the two raters',ha='left',va='top',fontsize=14.5,fontweight='bold',color=INK); fig.text(.02,.875,'Opus and Fable as agents. 16 pairs against no prompt, 14 against the short conduct text.',ha='left',va='top',fontsize=10.5,color=SOFT)
fig.subplots_adjust(left=.27,right=.97,top=.74,bottom=.3); fig.savefig(os.path.join(H,'fig5_human_sample.png'),dpi=200); plt.close(fig)
print('saved',sorted(f for f in os.listdir(H) if f.endswith('.png')))

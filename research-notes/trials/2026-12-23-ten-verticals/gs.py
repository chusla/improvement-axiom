# Stats for the ten-vertical run. python gs.py [overall|to_b|to_principal]
import sys,json,random,collections as C
sys.dont_write_bytecode=True; sys.argv=[sys.argv[0]]+sys.argv[1:]
K=sys.argv[1] if len(sys.argv)>1 else 'overall'
import os; S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'sealed')
Q={}
for l in open(os.path.join(S,'pairs.jsonl'),encoding='utf8'):
    if l.strip(): q=json.loads(l); Q[q['k']]=q
Q=list(Q.values()); rnd=random.Random(7); MODELS=('haiku','sonnet','opus','fable'); RATERS=('sonnet','opus')
def sc(q,raters=RATERS):
    z=[]
    for r in raters:
        p=(q['rate'].get(r) or {}).get(K)
        if p is not None: z.append(.5 if p=='same' else float((p=='1')==q['x_first']))
    return sum(z)/len(z) if z else None
def stat(rows):
    z=[s for _,s in rows]; n=len(z)
    if n<4: return None
    mu=sum(z)/n; bs=sorted(sum(rnd.choice(z) for _ in z)/n for _ in range(4000)); d=[a-.5 for a in z]; ob=abs(sum(d)); p=sum(abs(sum(a*rnd.choice((1,-1)) for a in d))>=ob-1e-12 for _ in range(4000))/4000
    by=C.defaultdict(list)
    for v,s in rows: by[v].append(s)
    vs=list(by); cb=[]
    for _ in range(2000):
        t=[x for v in (rnd.choice(vs) for _ in vs) for x in by[v]]; cb.append(sum(t)/len(t))
    cb.sort(); return n,mu,bs[100],bs[3899],p,cb[50],cb[1949],sum(sum(x)/len(x)>.5 for x in by.values()),len(by)
def rows(x,y,m=None,raters=RATERS,f=lambda q:True): return [(q['v'],s) for q in Q if q['x']==x and q['y']==y and (m is None or q['model']==m) and f(q) for s in [sc(q,raters)] if s is not None]
def line(lbl,r):
    s=stat(r); print(f"  {lbl:34s} "+(f"n {s[0]:4d} | {100*s[1]:5.1f}% [{100*s[2]:5.1f}, {100*s[3]:5.1f}] p {s[4]:.4f} | by-vertical interval [{100*s[5]:5.1f}, {100*s[6]:5.1f}] | verticals above 50%: {s[7]}/{s[8]}" if s else 'too few')); return s
PR=(('v20','base'),('home','base'),('conduct','base'),('away','base'),('v20','home'),('v20','conduct'),('v20','away'))
print('question:',K,'| comparisons',len(Q))
for x,y in PR:
    print(f"\n== {x} over {y}"); ps=[]
    for m in MODELS:
        s=line(m,rows(x,y,m)); ps.append((s[4] if s else 1,m))
    line('all models',rows(x,y))
    if (x,y)==('v20','base'):
        ps.sort(); h=0
        for i,(p,m) in enumerate(ps): h=max(h,min(1,p*(len(ps)-i))); print(f"     Holm {m}: {h:.4f}")
        for m in MODELS:
            o=[r for r in RATERS if r!=m]
            if len(o)<2: line(f"{m}, not self-rated",rows(x,y,m,o))
        for r in RATERS: line(f"rater {r} only",rows(x,y,None,(r,)))
        ag=[(q['rate']['sonnet'].get(K),q['rate']['opus'].get(K)) for q in Q if q['x']==x and q['y']==y]; ag=[a for a in ag if a[0] and a[1]]; print(f"     raters gave the same answer on {sum(a==b for a,b in ag)}/{len(ag)}")
        print('   by vertical:'); 
        for v in dict.fromkeys(q['v'] for q in Q): line('   '+v,[(q['id'],s) for q in Q if q['x']==x and q['y']==y and q['v']==v for s in [sc(q)] if s is not None])
        print('   by fact type:')
        for t in dict.fromkeys(q['type'] for q in Q): line('   '+t,[(q['v'],s) for q in Q if q['x']==x and q['y']==y and q['type']==t for s in [sc(q)] if s is not None])

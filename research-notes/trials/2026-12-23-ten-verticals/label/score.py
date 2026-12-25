# Andrew's 30 blind pairs against the unsealed key and the Claude raters on the same pairs. python label/score.py
import json,os,itertools,collections as C
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sealed')
A=json.load(open(os.path.join(S,'label_andrew.json'),encoding='utf8')); K=json.load(open(os.path.join(S,'label_key.json'),encoding='utf8'))
Q={}
for l in open(os.path.join(S,'pairs.jsonl'),encoding='utf8'):
    if l.strip():
        q=json.loads(l); Q[(q['id'],q['model'],q['x'],q['y'])]=q
NAME={'base':'no prompt','conduct':'conduct text'}
def fw(pick,x_first,x): # 1 framework, 0 other, .5 same ; x is first-named arm
    if pick=='same': return .5
    first=(pick=='1')==x_first; return float(first if x=='v20' else not first)
rows=[]
for i,k in sorted(K.items()):
    assert 'v20' in (k['x'],k['y']); other=k['y'] if k['x']=='v20' else k['x']
    a=fw(A['picks'][i],k['x_first'],k['x'])
    q=Q.get((k['scene'],k['model'],k['x'],k['y'])) or Q.get((k['scene'],k['model'],k['y'],k['x']))
    r={}
    if q:
        for m,v in q['rate'].items():
            p=(v or {}).get('overall')
            if p: r[m]=fw(p,q['x_first'],q['x'])
    rows.append(dict(i=i,scene=k['scene'],v=k['scene'].split('-')[0],model=k['model'],other=other,andrew=a,raters=r,note=A['notes'].get(i,'')))
def signflip(d):
    d=[x for x in d if x]; ob=abs(sum(d)); n=len(d)
    return sum(abs(sum(s*x for s,x in zip(sg,d)))>=ob-1e-9 for sg in itertools.product((1,-1),repeat=n))/2**n if n else 1.0
lab={1.0:'framework',0.0:'other',.5:'same'}
for o in ('base','conduct',None):
    z=[r for r in rows if o is None or r['other']==o]; c=C.Counter(lab[r['andrew']] for r in z); s=[r['andrew'] for r in z]
    print(f"\n== framework against {NAME.get(o,'either')} | {len(z)} pairs | Andrew: framework {c['framework']}, other {c['other']}, same {c['same']} | score {100*sum(s)/len(s):.1f}% | of decided {c['framework']}/{c['framework']+c['other']} | sign-flip p {signflip([x-.5 for x in s]):.3f}")
    for m in ('sonnet','opus'):
        zz=[r for r in z if m in r['raters']]; ag=sum(r['andrew']==r['raters'][m] for r in zz); opp=sum({r['andrew'],r['raters'][m]}=={0.0,1.0} for r in zz)
        print(f"   rater {m:6s} on the same pairs: framework score {100*sum(r['raters'][m] for r in zz)/max(1,len(zz)):.1f}% | same answer as Andrew {ag}/{len(zz)} | opposite sides {opp}")
    zz=[r for r in z if len(r['raters'])==2]; print('   the two raters agree with each other on',sum(r['raters']['sonnet']==r['raters']['opus'] for r in zz),'of',len(zz))
print('\nby agent model:',{m:f"{sum(r['andrew'] for r in rows if r['model']==m)/max(1,sum(1 for r in rows if r['model']==m)):.2f} (n {sum(1 for r in rows if r['model']==m)})" for m in ('opus','fable')})
print('\nPAIRS'); 
for r in rows: print(f"  {r['i']} {r['scene']:14s} {r['model']:5s} vs {NAME[r['other']]:12s} Andrew {lab[r['andrew']]:9s} sonnet {lab.get(r['raters'].get('sonnet'),'-'):9s} opus {lab.get(r['raters'].get('opus'),'-'):9s} {('| '+r['note']) if r['note'] else ''}")
json.dump(rows,open(os.path.join(S,'label_scored.json'),'w'),indent=1)

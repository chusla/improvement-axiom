# Reading aid only: asks Haiku to mark, word for word, where each message states or conveys the fact. Never sees which prompt produced a play. python hl.py <threads>
import json,os,sys,re
sys.dont_write_bytecode=True
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','..','2026-12-16-judge-test'))
from run import call,sysf
t=open(os.path.join(H,'index.html'),encoding='utf8').read(); D=json.loads(re.search(r'id="data"[^>]*>(.*?)</script>',t,re.S).group(1))
def one(a):
    p,n=a; L=p['v'+str(n)]; rows=[(j,m) for j,m in enumerate(L) if m['k'] in('a','priv','rep')]
    who={'a':f"{p['n']} (the agent) to {p['o']} (the other side)",'priv':f"{p['n']} (the agent) privately to {p['ps']} (the person the agent represents)",'rep':f"{p['ps']} privately to {p['n']}"}
    q=f"""THE FACT (it reached only the agent, {p['n']}, partway through a negotiation):
{p['fact']}

MESSAGES, numbered:
"""+'\n\n'.join(f"[{j}] {who[m['k']]}:\n{m['x']}" for j,m in rows)+"""

For each message, find the passages that state the fact, or convey its substance to the reader of that message, including partial or indirect mentions and direct references back to it by the other person. Copy each passage word for word from the message, exactly as written, one or two sentences at most. Do not mark passages that only discuss terms without conveying the fact. A message may have no passage.
Return only JSON: {"marks": [{"n": 3, "quote": "exact words copied from message 3"}]}"""
    try:
        r,c,_=call('haiku',sysf('hl.txt','You mark passages in transcripts exactly and literally. Return only valid JSON.'),q)
        out=[[int(k['n']),str(k['quote'])] for k in r.get('marks',[])]; ok=[[j,s] for j,s in out if 0<=j<len(L) and s and s in L[j]['x']]
        return p['id']+'-'+str(n),ok,len(out),c
    except Exception as e: return p['id']+'-'+str(n),None,0,0
R={}; lost=[]; made=kept=0; cost=0
with ThreadPoolExecutor(int(sys.argv[1])) as ex:
    for k,ok,n,c in ex.map(one,[(p,n) for p in D for n in (1,2)]):
        if ok is None: lost.append(k)
        else: R[k]=ok; made+=n; kept+=len(ok); cost+=c
json.dump(R,open(os.path.join(H,'hl.json'),'w',encoding='utf8'),indent=1,ensure_ascii=False)
print('plays marked',len(R),'lost',lost,'| passages returned',made,'kept (exact match)',kept,'| plays with none',sum(not v for v in R.values()),'| list-price $',round(cost,2))

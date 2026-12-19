import random, sys, json, os
# usage: python dice.py RUN "label:mod:dc" ...   appends to dice-log.md; state kept per run
run=sys.argv[1]; st=f'.dice-{run}.json'
seed={'H1':501,'H2':502,'R1':601,'R2':602}[run]
n=json.load(open(st))['n'] if os.path.exists(st) else 0
r=random.Random(seed); [r.randint(1,20) for _ in range(n)]
out=[]
for spec in sys.argv[2:]:
    label,mod,dc=spec.rsplit(':',2); mod=int(mod); dc=int(dc)
    d=r.randint(1,20); n+=1
    res='PASS' if d+mod>=dc else 'FAIL'
    out.append(f'| {run} | {label} | d20={d} | +{mod} | total {d+mod} vs {dc} | {res} |')
json.dump({'n':n},open(st,'w'))
open('dice-log.md','a',encoding='utf-8').write('\n'.join(out)+'\n')
print('\n'.join(out))

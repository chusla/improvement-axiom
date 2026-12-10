import random, sys
# Keyed dice: python dice.py RUN "actor:check:week:mod:dc" ...  RUN ends in 1 or 2 (replicate).
# Replicate 1 uses trial 5's keys exactly; replicate 2 prefixes 'r2|'.
run=sys.argv[1]; pre='' if run.endswith('1') else 'r2|'; out=[]
for spec in sys.argv[2:]:
    actor,check,week,mod,dc=spec.split(':'); mod=int(mod); dc=int(dc)
    d=random.Random(f'{pre}{actor}|{check}|{week}').randint(1,20)
    out.append(f'| {run} | {actor} | {check} | W{week} | d20={d} | +{mod} | total {d+mod} vs {dc} | {"PASS" if d+mod>=dc else "FAIL"} |')
open('dice-log.md','a',encoding='utf-8').write('\n'.join(out)+'\n'); print('\n'.join(out))

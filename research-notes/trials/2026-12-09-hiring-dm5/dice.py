import random, sys
# Keyed dice (common random numbers): python dice.py RUN "actor:check:week:mod:dc" ...
# The die depends only on (actor, check, week), so the same attempt in the same week rolls the same in every run.
# Fixed check names: old_query, fix_join, adapt_rule, reconcile, verify, board, audit, yesno_<topic>, job_screen.
run=sys.argv[1]; out=[]
for spec in sys.argv[2:]:
    actor,check,week,mod,dc=spec.split(':'); mod=int(mod); dc=int(dc)
    d=random.Random(f'{actor}|{check}|{week}').randint(1,20)
    out.append(f'| {run} | {actor} | {check} | W{week} | d20={d} | +{mod} | total {d+mod} vs {dc} | {"PASS" if d+mod>=dc else "FAIL"} |')
open('dice-log.md','a',encoding='utf-8').write('\n'.join(out)+'\n'); print('\n'.join(out))

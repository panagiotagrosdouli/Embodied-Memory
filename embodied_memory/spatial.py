import random
from statistics import mean

ROOMS=("hall","lab","office","kitchen","storage")
DIST=((0,2,3,5,6),(2,0,1,3,4),(3,1,0,2,3),(5,3,2,0,1),(6,4,3,1,0))
CONTEXTS=("morning","evening")
OBJECTS=("mug","keys","book")
FAV={("morning","mug"):3,("evening","mug"):1,("morning","keys"):0,
     ("evening","keys"):4,("morning","book"):2,("evening","book"):1}

def trial(seed,steps=120,detect=.85):
    if steps<1 or not 0<detect<=1: raise ValueError("invalid settings")
    rng=random.Random(seed)
    cases=[]
    for _ in range(steps):
        c=rng.choice(CONTEXTS);o=rng.choice(OBJECTS)
        target=FAV[c,o] if rng.random()<.75 else rng.randrange(len(ROOMS))
        cases.append((c,o,target,[[rng.random() for _ in ROOMS] for _ in range(3)]))
    result={}
    for policy in ("nearest","last_seen","context_cost"):
        last={};counts={};cost=visits=found=0
        for c,o,target,draws in cases:
            pos=0
            counts.setdefault((c,o),[1.]*len(ROOMS))
            weights=counts[c,o][:]
            success=False
            for sweep in range(3):
                remaining=set(range(len(ROOMS)))
                while remaining:
                    if policy=="nearest": i=min(remaining,key=lambda j:(DIST[pos][j],j))
                    elif policy=="last_seen": i=min(remaining,key=lambda j:(j!=last.get(o),DIST[pos][j],j))
                    else: i=max(remaining,key=lambda j:(weights[j]/(1+DIST[pos][j]),-j))
                    cost+=DIST[pos][i];visits+=1;pos=i;remaining.remove(i)
                    if i==target and draws[sweep][i]<detect:
                        found+=1;last[o]=i;counts[c,o][i]+=1;success=True;break
                    weights[i]*=1-detect
                if success: break
        result[policy]={"success_rate":found/steps,"mean_travel_cost":cost/steps,"mean_visits":visits/steps}
    return result

def benchmark(seeds=30,steps=120):
    if seeds<1: raise ValueError("positive seed count required")
    rows=[{"seed":s,"detection":d,"metrics":trial(s,steps,d)} for d in (.55,.85,1.) for s in range(seeds)]
    return {"rows":rows,"summary":{str(d):{p:{m:mean(r["metrics"][p][m] for r in rows if r["detection"]==d)
        for m in ("success_rate","mean_travel_cost","mean_visits")} for p in ("nearest","last_seen","context_cost")} for d in (.55,.85,1.)}}

if __name__=="__main__":
    import argparse,json
    from pathlib import Path
    p=argparse.ArgumentParser(description="Phase 3 stress benchmark")
    p.add_argument("--seeds",type=int,default=30)
    p.add_argument("--steps",type=int,default=120)
    p.add_argument("--output",type=Path,default=Path("results/phase3.json"))
    a=p.parse_args()
    result=benchmark(a.seeds,a.steps)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result["summary"],indent=2))

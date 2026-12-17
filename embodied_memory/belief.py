import random
from statistics import mean
from . import Memory

class Belief:
    def __init__(self,rooms,hazard=0.1):
        if not rooms or not 0<=hazard<=1: raise ValueError("invalid model")
        self.rooms=tuple(rooms)
        self.hazard=hazard
        self.state={}
    def prior(self,obj,tick):
        old,last=self.state.get(obj,([1/len(self.rooms)]*len(self.rooms),tick))
        retain=(1-self.hazard)**max(0,tick-last)
        return [retain*p+(1-retain)/len(self.rooms) for p in old]
    def rank(self,obj,tick,excluded=()):
        p=self.prior(obj,tick)
        return [r for r in sorted(self.rooms,key=lambda r:-p[self.rooms.index(r)]) if r not in excluded]
    def observe(self,obj,room,tick,found=True):
        p=self.prior(obj,tick)
        i=self.rooms.index(room)
        if found:
            p=[float(j==i) for j in range(len(p))]
        else:
            p[i]=0
            total=sum(p)
            if not total: raise ValueError("inconsistent observation")
            p=[v/total for v in p]
        self.state[obj]=(p,tick)

def trial(seed,steps=100,relocation=0.1):
    if steps<1 or not 0<=relocation<=1: raise ValueError("invalid scenario")
    rng=random.Random(seed)
    rooms=("hall","lab","office","kitchen","storage")
    objects=("mug","keys","book")
    locations={o:rng.choice(rooms) for o in objects}
    recency=Memory()
    belief=Belief(rooms)
    last={}
    totals={p:0 for p in ("static","recency","last_seen","belief")}
    for t in range(steps):
        obj=rng.choice(objects)
        if rng.random()<relocation:
            locations[obj]=rng.choice(rooms)
        target=locations[obj]
        orders={"static":list(rooms),"recency":recency.rank(obj,rooms,t),
                "last_seen":sorted(rooms,key=lambda r:r!=last.get(obj))}
        for p,order in orders.items():
            totals[p]+=order.index(target)+1
        visited=set()
        while True:
            room=belief.rank(obj,t,visited)[0]
            totals["belief"]+=1
            belief.observe(obj,room,t,room==target)
            if room==target: break
            visited.add(room)
        recency.observe(obj,target,t)
        last[obj]=target
    return {p:v/steps for p,v in totals.items()}

def benchmark(seeds=30,steps=100):
    if seeds<1: raise ValueError("invalid seed count")
    rows=[{"seed":s,"relocation":h,"mean_visits":trial(s,steps,h)}
          for h in (0.,0.1,0.3,0.6) for s in range(seeds)]
    return {"rows":rows,"summary":{str(h):{p:mean(r["mean_visits"][p] for r in rows if r["relocation"]==h)
            for p in ("static","recency","last_seen","belief")} for h in (0.,0.1,0.3,0.6)}}

if __name__=="__main__":
    import argparse
    import json
    from pathlib import Path
    parser=argparse.ArgumentParser(description="Multi-seed synthetic benchmark")
    parser.add_argument("--seeds",type=int,default=30)
    parser.add_argument("--steps",type=int,default=100)
    parser.add_argument("--output",type=Path,default=Path("results/advanced.json"))
    args=parser.parse_args()
    result=benchmark(args.seeds,args.steps)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result["summary"],indent=2))

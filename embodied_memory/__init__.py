import math
import random

class Memory:
    def __init__(self, decay=0.12):
        if decay < 0:
            raise ValueError("decay must be nonnegative")
        self.decay=decay
        self.events=[]
    def observe(self, obj, room, tick):
        self.events.append((obj,room,tick))
    def rank(self, obj, rooms, tick):
        rooms=list(dict.fromkeys(rooms))
        scores={r:0.0 for r in rooms}
        for o,r,t in self.events:
            if o==obj and r in scores and t<=tick:
                scores[r]+=math.exp(-self.decay*(tick-t))
        return sorted(rooms,key=lambda r:-scores[r])

def trial(seed=42, steps=80):
    if steps<1:
        raise ValueError("steps must be positive")
    rng=random.Random(seed)
    rooms=["hall","kitchen","lab","office"]
    objects=["mug","keys","book"]
    locations={o:rng.choice(rooms) for o in objects}
    mem=Memory()
    rows=[]
    for t in range(steps):
        obj=rng.choice(objects)
        if t and t%11==0:
            locations[obj]=rng.choice(rooms)
        target=locations[obj]
        order=mem.rank(obj,rooms,t)
        rows.append((rooms.index(target)+1,order.index(target)+1))
        mem.observe(obj,target,t)
    return {"queries":steps,"static_mean_visits":sum(a for a,b in rows)/steps,
            "memory_mean_visits":sum(b for a,b in rows)/steps,
            "static_total":sum(a for a,b in rows),"memory_total":sum(b for a,b in rows)}

import argparse,gzip,hashlib,json,math,urllib.request
from collections import Counter,defaultdict
from pathlib import Path
COMMIT="f3c4f35bc397aff4d5236e269efe3ff41f6d218e"
ROOT=f"https://raw.githubusercontent.com/allenai/robothor-challenge/{COMMIT}/dataset/val/episodes"
def evaluate(episodes):
    histories=defaultdict(Counter);last={};results=[]
    for e in episodes:
        key=(e["scene"],e["object_type"])
        path=e["shortest_path"]
        if not path:raise ValueError("empty reference path")
        p=path[-1];target=(math.floor(float(p["x"])/2),math.floor(float(p["z"])/2))
        hist=histories[key]
        if hist:
            predicted=min(hist,key=lambda q:(-hist[q],q))
            results.append({"frequency_hit":predicted==target,"last_seen_hit":last[key]==target})
        hist[target]+=1;last[key]=target
    n=len(results)
    return {"episodes":len(episodes),"scored_after_first_observation":n,
            "frequency_hits":sum(r["frequency_hit"] for r in results),
            "last_seen_hits":sum(r["last_seen_hit"] for r in results)}
def run():
    rows=[]
    for i in range(1,6):
        name=f"FloorPlan_Val1_{i}.json.gz";url=f"{ROOT}/{name}"
        with urllib.request.urlopen(url,timeout=60) as f:data=f.read(2000001)
        if len(data)>2000000:raise ValueError("file too large")
        episodes=json.loads(gzip.decompress(data))
        rows.append({"file":name,"url":url,"sha256":hashlib.sha256(data).hexdigest(),"metrics":evaluate(episodes)})
    return {"scope":"external simulator annotation endpoint prediction, not ObjectNav success or temporal relocation","source_commit":COMMIT,"rows":rows}

def main():
    parser=argparse.ArgumentParser(description="RoboTHOR endpoint-memory replay")
    parser.add_argument("--output",type=Path,default=Path("results/external.json"))
    a=parser.parse_args();r=run();a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(r,indent=2,allow_nan=False)+"\n")
    print(json.dumps({**r,"metrics":{k:v for k,v in r.get("metrics",{}).items() if k!="rows"}} if "metrics" in r else r,indent=2,allow_nan=False))
if __name__=="__main__":main()

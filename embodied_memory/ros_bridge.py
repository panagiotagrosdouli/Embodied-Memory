import json
import math

def number(value):
    if type(value) not in (int,float) or not math.isfinite(value):
        raise ValueError("finite numeric value required")
    return float(value)

def integer(value,lo,hi):
    if type(value) is not int or not lo<=value<=hi:
        raise ValueError("integer outside supported range")
    return value
from .belief import Belief
def evaluate(payload):
    rooms=payload["rooms"]
    obj=payload["object"]
    tick=integer(payload["tick"],0,1000000000)
    if not isinstance(rooms,list) or not 2<=len(rooms)<=100 or any(not isinstance(r,str) or not r for r in rooms) or len(set(rooms))!=len(rooms):
        raise ValueError("unique room names required")
    if not isinstance(obj,str) or not obj: raise ValueError("object name required")
    obs=payload["observations"]
    if not isinstance(obs,list) or len(obs)>1000: raise ValueError("invalid observations")
    b=Belief(rooms)
    last=-1
    for o in obs:
        t=integer(o["tick"],0,tick)
        if t<last or type(o["found"]) is not bool: raise ValueError("invalid observation ordering or flag")
        b.observe(obj,o["room"],t,o["found"]);last=t
    return {"ranked_rooms":b.rank(obj,tick),"probabilities":dict(zip(rooms,b.prior(obj,tick)))}

def respond(raw):
    request_id=None
    try:
        if len(raw)>250000: raise ValueError("request too large")
        request=json.loads(raw)
        request_id=request["id"]
        if not isinstance(request_id,str) or not 1<=len(request_id)<=128:
            raise ValueError("invalid request id")
        result=evaluate(request["payload"])
        return json.dumps({"id":request_id,"ok":True,"result":result},allow_nan=False)
    except (ValueError,TypeError,KeyError,IndexError,OverflowError) as exc:
        return json.dumps({"id":request_id,"ok":False,"error":str(exc)[:200]})

def main():
    import rclpy
    from rclpy.node import Node
    from std_msgs.msg import String
    rclpy.init()
    node=Node("embodied_memory_research_adapter")
    publisher=node.create_publisher(String,"/embodied_memory/result",10)
    def callback(msg):
        out=String();out.data=respond(msg.data);publisher.publish(out)
    subscription=node.create_subscription(String,"/embodied_memory/request",callback,10)
    try: rclpy.spin(node)
    except KeyboardInterrupt: pass
    finally:
        node.destroy_node()
        if rclpy.ok(): rclpy.shutdown()

if __name__=="__main__":main()

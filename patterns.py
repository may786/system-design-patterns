from collections import deque
from dataclasses import dataclass
class CircuitOpen(Exception): pass
class CircuitBreaker:
    def __init__(self, limit, cooldown, clock):
        if limit<1 or cooldown<0: raise ValueError('invalid settings')
        self.limit=limit;self.cooldown=cooldown;self.clock=clock;self.failures=0;self.opened=None
    def call(self, fn):
        if self.opened is not None and self.clock()-self.opened<self.cooldown: raise CircuitOpen()
        try:
            result=fn()
        except Exception:
            self.failures+=1
            if self.failures>=self.limit:self.opened=self.clock()
            raise
        self.failures=0;self.opened=None;return result
class TTLCache:
    def __init__(self, clock):self.clock=clock;self.items={}
    def set(self,key,value,ttl):
        if ttl<=0:raise ValueError('positive TTL required')
        self.items[key]=(value,self.clock()+ttl)
    def get(self,key):
        item=self.items.get(key)
        if item is None:return None
        if item[1]<=self.clock():self.items.pop(key);return None
        return item[0]
class EventBus:
    def __init__(self):self.handlers={}
    def subscribe(self,topic,handler):self.handlers.setdefault(topic,[]).append(handler)
    def publish(self,topic,event):
        for fn in list(self.handlers.get(topic,[])):fn(event)
class IdempotencyStore:
    def __init__(self):self.completed={}
    def execute(self,key,payload,handler):
        if key in self.completed:
            previous,result=self.completed[key]
            if previous!=payload:raise ValueError('key reused with different payload')
            return result
        result=handler(payload);self.completed[key]=(payload,result);return result
class WorkQueue:
    def __init__(self):self.pending=deque();self.dead=[]
    def enqueue(self,job):self.pending.append((job,0))
    def run_once(self,handler,max_attempts=3):
        if not self.pending:return False
        job,n=self.pending.popleft()
        try:handler(job)
        except Exception:
            if n+1>=max_attempts:self.dead.append(job)
            else:self.pending.append((job,n+1))
        return True
def retry(operation,attempts,delay):
    if attempts<1:raise ValueError('positive attempts required')
    for i in range(attempts):
        try:return operation()
        except Exception:
            if i==attempts-1:raise
            delay(2**i)

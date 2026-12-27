import unittest
from patterns import *
class Patterns(unittest.TestCase):
 def test_cache(self):
    t=[0];c=TTLCache(lambda:t[0]);c.set('x',5,2);self.assertEqual(c.get('x'),5);t[0]=2;self.assertIsNone(c.get('x'))
 def test_breaker(self):
    t=[0];b=CircuitBreaker(2,10,lambda:t[0])
    for _ in range(2):
      with self.assertRaises(ZeroDivisionError):b.call(lambda:1/0)
    with self.assertRaises(CircuitOpen):b.call(lambda:42)
    t[0]=10;self.assertEqual(b.call(lambda:42),42)
 def test_bus(self):
    out=[];b=EventBus();b.subscribe('sale',out.append);b.publish('sale',7);self.assertEqual(out,[7])
 def test_idempotency(self):
    s=IdempotencyStore();self.assertEqual(s.execute('a',3,lambda x:x*2),6);self.assertEqual(s.execute('a',3,lambda x:0),6)
    with self.assertRaises(ValueError):s.execute('a',4,lambda x:0)
 def test_queue(self):
    q=WorkQueue();q.enqueue('job');q.run_once(lambda x:1/0,2);q.run_once(lambda x:1/0,2);self.assertEqual(q.dead,['job'])
 def test_retry(self):
    values=iter([0,0,2]);delays=[];self.assertEqual(retry(lambda:10/next(values),3,delays.append),5);self.assertEqual(delays,[1,2])
if __name__=='__main__':unittest.main()

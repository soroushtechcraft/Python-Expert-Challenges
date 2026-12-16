from heapq import heappop, heappush
from itertools import count


def merge_sorted(streams, *, key=lambda x: x):
    serial=count(); its=[iter(s) for s in streams]; heap=[]
    for i,it in enumerate(its):
        try: v=next(it)
        except StopIteration: continue
        heappush(heap,(key(v),i,next(serial),v))
    while heap:
        _,i,_,v=heappop(heap); yield v
        try: n=next(its[i])
        except StopIteration: continue
        heappush(heap,(key(n),i,next(serial),n))

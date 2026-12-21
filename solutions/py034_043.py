"""Reference implementations for PY-034–PY-043."""
from __future__ import annotations

import heapq
import itertools
import math
import tempfile
from collections import Counter
from collections.abc import Callable, Iterable
from pathlib import Path
from typing import TypeVar

K=TypeVar("K"); V=TypeVar("V")

class IndexedMinHeap:
    def __init__(self): self.h=[]; self.pos={}; self.seq=itertools.count()
    def __len__(self): return len(self.h)
    def _swap(self,i,j):
        self.h[i],self.h[j]=self.h[j],self.h[i]; self.pos[self.h[i][2]]=i; self.pos[self.h[j][2]]=j
    def _up(self,i):
        while i:
            p=(i-1)//2
            if self.h[p][:2] <= self.h[i][:2]: break
            self._swap(i,p); i=p
    def _down(self,i):
        while True:
            c=min((j for j in (2*i+1,2*i+2) if j<len(self.h)),key=lambda j:self.h[j][:2],default=i)
            if self.h[i][:2] <= self.h[c][:2]: return
            self._swap(i,c); i=c
    def push(self,key,priority):
        if key in self.pos: raise KeyError(key)
        if not math.isfinite(priority): raise ValueError("priority must be finite")
        self.pos[key]=len(self.h); self.h.append((priority,next(self.seq),key)); self._up(len(self.h)-1)
    def update(self,key,priority):
        if key not in self.pos: raise KeyError(key)
        if not math.isfinite(priority): raise ValueError("priority must be finite")
        i=self.pos[key]; old=self.h[i]; self.h[i]=(priority,old[1],key)
        self._up(i); self._down(self.pos[key])
    def remove(self,key):
        if key not in self.pos: raise KeyError(key)
        i=self.pos.pop(key); priority=self.h[i][0]; last=self.h.pop()
        if i<len(self.h):
            self.h[i]=last; self.pos[last[2]]=i; self._up(i); self._down(self.pos[last[2]])
        return priority
    def pop(self):
        if not self.h: raise IndexError("pop from empty heap")
        key=self.h[0][2]; return key,self.remove(key)

class LFUCache:
    def __init__(self,capacity):
        if capacity<0: raise ValueError("capacity must be non-negative")
        self.capacity=capacity; self.data={}; self.freq={}; self.groups={}; self.minimum=0
    def _touch(self,k):
        f=self.freq[k]; del self.groups[f][k]
        if not self.groups[f]:
            del self.groups[f]
            if self.minimum==f: self.minimum+=1
        self.freq[k]=f+1; self.groups.setdefault(f+1,{})[k]=None
    def get(self,k,default=None):
        if k not in self.data: return default
        self._touch(k); return self.data[k]
    def put(self,k,v):
        if not self.capacity: return
        if k in self.data: self.data[k]=v; self._touch(k); return
        if len(self.data)>=self.capacity:
            victim=next(iter(self.groups[self.minimum])); del self.groups[self.minimum][victim]
            if not self.groups[self.minimum]: del self.groups[self.minimum]
            del self.data[victim]; del self.freq[victim]
        self.data[k]=v; self.freq[k]=1; self.groups.setdefault(1,{})[k]=None; self.minimum=1

class IntervalMap:
    def __init__(self): self.items=[]
    def assign(self,start,end,value):
        if start>=end: raise ValueError("start must be less than end")
        out=[]
        for a,b,v in self.items:
            if b<=start or a>=end: out.append((a,b,v))
            else:
                if a<start: out.append((a,start,v))
                if b>end: out.append((end,b,v))
        out.append((start,end,value)); out.sort()
        merged=[]
        for a,b,v in out:
            if merged and merged[-1][1]==a and merged[-1][2]==v:
                x, _, z = merged.pop(); merged.append((x,b,z))
            else: merged.append((a,b,v))
        self.items=merged
    def get(self,p,default=None):
        for a,b,v in self.items:
            if a<=p<b: return v
            if p<a: break
        return default
    def intervals(self): return tuple(self.items)

def external_merge_sort(values:Iterable[int],chunk_size:int=1000):
    if chunk_size<=0: raise ValueError("chunk_size must be positive")
    with tempfile.TemporaryDirectory() as d:
        paths=[]; chunk=[]
        for x in values:
            chunk.append(x)
            if len(chunk)==chunk_size:
                paths.append(_write_run(chunk,Path(d),len(paths))); chunk=[]
        if chunk: paths.append(_write_run(chunk,Path(d),len(paths)))
        streams=[p.open(encoding="ascii") for p in paths]
        try: yield from heapq.merge(*((int(line) for line in s) for s in streams))
        finally:
            for s in streams: s.close()
def _write_run(chunk,d,i):
    p=d/f"run-{i}.txt"
    with p.open("w",encoding="ascii") as f:
        for x in sorted(chunk): f.write(f"{x}\n")
    return p

def astar(start,goal,neighbors:Callable,heuristic:Callable):
    start_h = heuristic(start)
    if start_h < 0 or not math.isfinite(start_h):
        raise ValueError("heuristic must be finite and non-negative")
    q=[(start_h,0,0,start)]; seq=itertools.count(1); best={start:0}; parent={}
    while q:
        _,_,cost,node=heapq.heappop(q)
        if cost!=best.get(node): continue
        if node==goal:
            path=[node]
            while node in parent: node=parent[node]; path.append(node)
            return list(reversed(path)),cost
        for nxt,w in neighbors(node):
            if w<0 or not math.isfinite(w): raise ValueError("edge cost must be finite and non-negative")
            new=cost+w
            if new<best.get(nxt,math.inf):
                h=heuristic(nxt)
                if h<0 or not math.isfinite(h): raise ValueError("heuristic must be finite and non-negative")
                best[nxt]=new; parent[nxt]=node; heapq.heappush(q,(new+h,next(seq),new,nxt))
    return None

def longest_unique_substring(text):
    last={}; left=best_start=best_len=0
    for right,ch in enumerate(text):
        if ch in last and last[ch]>=left: left=last[ch]+1
        last[ch]=right
        if right-left+1>best_len: best_start,best_len=left,right-left+1
    return best_start,best_len,text[best_start:best_start+best_len]

class SuffixAutomaton:
    def __init__(self,text):
        self.next=[{}]; self.link=[-1]; self.length=[0]; last=0
        for ch in text:
            cur=len(self.next); self.next.append({}); self.length.append(self.length[last]+1); self.link.append(0); p=last
            while p>=0 and ch not in self.next[p]: self.next[p][ch]=cur; p=self.link[p]
            if p>=0:
                q=self.next[p][ch]
                if self.length[p]+1==self.length[q]: self.link[cur]=q
                else:
                    clone=len(self.next); self.next.append(self.next[q].copy()); self.length.append(self.length[p]+1); self.link.append(self.link[q])
                    while p>=0 and self.next[p].get(ch)==q: self.next[p][ch]=clone; p=self.link[p]
                    self.link[q]=self.link[cur]=clone
            last=cur
    def contains(self,pattern):
        s=0
        for ch in pattern:
            if ch not in self.next[s]: return False
            s=self.next[s][ch]
        return True

def streaming_top_k(values,k):
    if k<0: raise ValueError("k must be non-negative")
    counts=Counter(); first={}
    for i,x in enumerate(values): counts[x]+=1; first.setdefault(x,i)
    return sorted(counts.items(),key=lambda item:(-item[1],first[item[0]]))[:k]

class RollbackDSU:
    def __init__(self,n):
        if n<0: raise ValueError("size must be non-negative")
        self.parent=list(range(n)); self.size=[1]*n; self.history=[]
    def find(self,x):
        if not 0<=x<len(self.parent): raise IndexError(x)
        while self.parent[x]!=x: x=self.parent[x]
        return x
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a==b: self.history.append(None); return False
        if self.size[a]<self.size[b]: a,b=b,a
        self.history.append((b,a,self.size[a])); self.parent[b]=a; self.size[a]+=self.size[b]; return True
    def snapshot(self): return len(self.history)
    def rollback(self,snapshot):
        if not 0<=snapshot<=len(self.history): raise ValueError("invalid snapshot")
        while len(self.history)>snapshot:
            item=self.history.pop()
            if item:
                child,root,old=item; self.parent[child]=child; self.size[root]=old

class PersistentSegmentTree:
    def __init__(self,values,_root=None):
        self.values=tuple(values); self.root=_root if _root is not None else self._build(0,len(self.values))
    def _build(self,lo,hi):
        if lo>=hi: return None
        if hi-lo==1: return (self.values[lo],None,None)
        mid=(lo+hi)//2; l=self._build(lo,mid); r=self._build(mid,hi)
        return ((l[0] if l else 0)+(r[0] if r else 0),l,r)
    def update(self,index,value):
        if not 0<=index<len(self.values): raise IndexError(index)
        def change(node,lo,hi):
            if hi-lo==1: return (value,None,None)
            mid=(lo+hi)//2; l,r=node[1],node[2]
            if index<mid: l=change(l,lo,mid)
            else: r=change(r,mid,hi)
            return ((l[0] if l else 0)+(r[0] if r else 0),l,r)
        vals=list(self.values); vals[index]=value
        return PersistentSegmentTree(vals,change(self.root,0,len(vals)))
    def range_sum(self,start,end):
        if not 0<=start<=end<=len(self.values): raise IndexError("invalid range")
        def query(node,lo,hi):
            if node is None or end<=lo or hi<=start: return 0
            if start<=lo and hi<=end: return node[0]
            mid=(lo+hi)//2
            return query(node[1],lo,mid)+query(node[2],mid,hi)
        return query(self.root,0,len(self.values))

import pytest

from solutions.py034_043 import (
    IndexedMinHeap,
    IntervalMap,
    LFUCache,
    PersistentSegmentTree,
    RollbackDSU,
    SuffixAutomaton,
    astar,
    external_merge_sort,
    longest_unique_substring,
    streaming_top_k,
)

def test_py034_heap():
 h=IndexedMinHeap(); h.push("a",5); h.push("b",2); h.push("c",3); h.update("a",1)
 assert h.pop()==("a",1); assert h.remove("c")==3; assert h.pop()==("b",2)
 with pytest.raises(IndexError): h.pop()
 with pytest.raises(ValueError): h.push("x",float("inf"))

def test_py035_lfu():
 c=LFUCache(2); c.put("a",1); c.put("b",2); assert c.get("a")==1; c.put("c",3)
 assert c.get("b") is None and c.get("a")==1 and c.get("c")==3
 z=LFUCache(0); z.put("x",1); assert z.get("x") is None

def test_py036_interval_map():
 m=IntervalMap(); m.assign(0,10,"a"); m.assign(3,7,"b"); m.assign(7,9,"a")
 assert m.intervals()==((0,3,"a"),(3,7,"b"),(7,10,"a")); assert m.get(6)=="b"; assert m.get(10) is None
 with pytest.raises(ValueError): m.assign(2,2,"x")

def test_py037_external_sort():
 assert list(external_merge_sort([5,-1,4,4,0,9],2))==[-1,0,4,4,5,9]
 assert list(external_merge_sort([]))==[]
 with pytest.raises(ValueError): list(external_merge_sort([1],0))

def test_py038_astar():
 g={"s":[("a",5),("b",1)],"b":[("a",1),("g",9)],"a":[("g",1)],"g":[]}
 assert astar("s","g",lambda n:g[n],lambda _:0)==(["s","b","a","g"],3)
 assert astar(0,2,lambda n:[],lambda _:0) is None
 with pytest.raises(ValueError): astar(0,1,lambda n:[(1,-1)],lambda _:0)

def test_py039_unique_substring():
 assert longest_unique_substring("abcabcbb")== (0,3,"abc")
 assert longest_unique_substring("bbbbb")== (0,1,"b")
 assert longest_unique_substring("")== (0,0,"")

def test_py040_suffix_automaton():
 a=SuffixAutomaton("abracadabra")
 assert a.contains("cada") and a.contains("") and not a.contains("cadx")

def test_py041_top_k():
 assert streaming_top_k(["b","a","b","a","c"],2)==[("b",2),("a",2)]
 assert streaming_top_k([],3)==[]
 with pytest.raises(ValueError): streaming_top_k([1],-1)

def test_py042_rollback_dsu():
 d=RollbackDSU(5); base=d.snapshot(); d.union(0,1); mid=d.snapshot(); d.union(1,2)
 assert d.find(0)==d.find(2); d.rollback(mid); assert d.find(0)!=d.find(2)
 d.rollback(base); assert d.find(0)!=d.find(1)

def test_py043_persistent_tree():
 t=PersistentSegmentTree([1,2,3,4]); u=t.update(1,20)
 assert t.range_sum(0,4)==10 and u.range_sum(0,4)==28 and u.range_sum(1,3)==23
 with pytest.raises(IndexError): t.range_sum(0,5)

import asyncio


def _positive(limit):
    if isinstance(limit,bool) or not isinstance(limit,int) or limit<1: raise ValueError("limit must be positive")

async def bounded_map(function, items, *, limit):
    _positive(limit); values=list(items); results=[None]*len(values)
    queue=asyncio.Queue()
    for pair in enumerate(values): queue.put_nowait(pair)
    workers=min(limit,len(values))
    for _ in range(workers): queue.put_nowait(None)
    async def worker():
        while True:
            job=await queue.get()
            if job is None: return
            i,value=job; results[i]=await function(value)
    async with asyncio.TaskGroup() as group:
        for _ in range(workers): group.create_task(worker())
    return results

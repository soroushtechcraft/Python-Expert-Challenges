import sqlite3


class LeaseQueue:
    def __init__(self,path):
        self.db=sqlite3.connect(path,isolation_level=None,timeout=5)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY,payload TEXT NOT NULL,owner TEXT,lease_until REAL,done INTEGER NOT NULL DEFAULT 0)")
    def enqueue(self,payload): return self.db.execute("INSERT INTO jobs(payload) VALUES(?)",(payload,)).lastrowid
    def claim(self,owner,now,lease_seconds):
        if not owner or lease_seconds<=0: raise ValueError("owner and positive lease required")
        self.db.execute("BEGIN IMMEDIATE")
        try:
            row=self.db.execute("SELECT id,payload FROM jobs WHERE done=0 AND (owner IS NULL OR lease_until<=?) ORDER BY id LIMIT 1",(now,)).fetchone()
            if row is None: self.db.execute("COMMIT"); return None
            n=self.db.execute("UPDATE jobs SET owner=?,lease_until=? WHERE id=? AND done=0 AND (owner IS NULL OR lease_until<=?)",(owner,now+lease_seconds,row[0],now)).rowcount
            if n!=1: self.db.execute("ROLLBACK"); return None
            self.db.execute("COMMIT"); return (row[0],row[1])
        except BaseException:
            if self.db.in_transaction: self.db.execute("ROLLBACK")
            raise
    def close(self): self.db.close()

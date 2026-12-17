class ConflictError(RuntimeError):
    pass


def initialize(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS documents("
        "id TEXT PRIMARY KEY, body TEXT NOT NULL, "
        "version INTEGER NOT NULL CHECK(version >= 0))"
    )
    conn.commit()


def create(conn, doc_id, body):
    if not doc_id:
        raise ValueError("doc_id must not be empty")
    conn.execute("INSERT INTO documents VALUES (?, ?, 0)", (doc_id, body))
    conn.commit()


def update(conn, doc_id, expected_version, body):
    if (
        isinstance(expected_version, bool)
        or not isinstance(expected_version, int)
        or expected_version < 0
    ):
        raise ValueError("invalid version")
    try:
        cursor = conn.execute(
            "UPDATE documents SET body = ?, version = version + 1 "
            "WHERE id = ? AND version = ?",
            (body, doc_id, expected_version),
        )
        if cursor.rowcount != 1:
            conn.rollback()
            raise ConflictError("missing document or stale version")
        conn.commit()
        return expected_version + 1
    except Exception:
        if conn.in_transaction:
            conn.rollback()
        raise


def read(conn, doc_id):
    row = conn.execute(
        "SELECT body, version FROM documents WHERE id = ?", (doc_id,)
    ).fetchone()
    if row is None:
        raise KeyError(doc_id)
    return row

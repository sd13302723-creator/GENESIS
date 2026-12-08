import sqlite3
from typing import Any, Dict, List, Optional


def record_mistake(conn: sqlite3.Connection, item_type: str, item_id: int) -> Dict[str, Any]:
    conn.execute(
        """
        INSERT INTO user_errors (item_type, item_id, mistakes_count, last_error)
        VALUES (?, ?, 1, CURRENT_TIMESTAMP)
        ON CONFLICT(item_type, item_id) DO UPDATE SET
            mistakes_count = user_errors.mistakes_count + 1,
            last_error = CURRENT_TIMESTAMP;
        """,
        (item_type, item_id),
    )
    conn.commit()
    row = conn.execute(
        """
        SELECT id, item_type, item_id, mistakes_count, last_error
        FROM user_errors
        WHERE item_type = ? AND item_id = ?;
        """,
        (item_type, item_id),
    ).fetchone()
    return dict(row) if row is not None else {}


def clear_mistake(conn: sqlite3.Connection, item_type: str, item_id: int) -> None:
    conn.execute(
        "DELETE FROM user_errors WHERE item_type = ? AND item_id = ?;",
        (item_type, item_id),
    )
    conn.commit()


def list_errors(conn: sqlite3.Connection, min_mistakes: int = 1) -> List[Dict[str, Any]]:
    rows = conn.execute(
        """
        SELECT id, item_type, item_id, mistakes_count, last_error
        FROM user_errors
        WHERE mistakes_count >= ?
        ORDER BY mistakes_count DESC, last_error DESC;
        """,
        (min_mistakes,),
    ).fetchall()
    return [dict(r) for r in rows]

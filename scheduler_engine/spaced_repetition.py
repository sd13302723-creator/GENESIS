import sqlite3
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List


def compute_interval_days(mistakes_count: int) -> int:
    if mistakes_count <= 1:
        return 1
    if mistakes_count == 2:
        return 3
    if mistakes_count == 3:
        return 7
    if mistakes_count == 4:
        return 14
    return 30


def schedule_review(
    conn: sqlite3.Connection,
    item_type: str,
    item_id: int,
    mistakes_count: int,
) -> Dict[str, Any]:
    interval_days = compute_interval_days(mistakes_count)
    next_dt = datetime.now(timezone.utc) + timedelta(days=interval_days)
    next_review_iso = next_dt.strftime("%Y-%m-%d %H:%M:%S")

    conn.execute(
        """
        INSERT INTO review_queue (item_type, item_id, next_review, interval_days)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(item_type, item_id) DO UPDATE SET
            next_review = excluded.next_review,
            interval_days = excluded.interval_days;
        """,
        (item_type, item_id, next_review_iso, interval_days),
    )
    conn.commit()
    row = conn.execute(
        """
        SELECT id, item_type, item_id, next_review, interval_days
        FROM review_queue
        WHERE item_type = ? AND item_id = ?;
        """,
        (item_type, item_id),
    ).fetchone()
    return dict(row) if row is not None else {}


def get_due_reviews(conn: sqlite3.Connection, now_iso: str | None = None) -> List[Dict[str, Any]]:
    ref_time = now_iso or datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    rows = conn.execute(
        """
        SELECT id, item_type, item_id, next_review, interval_days
        FROM review_queue
        WHERE next_review <= ?
        ORDER BY next_review ASC;
        """,
        (ref_time,),
    ).fetchall()
    return [dict(r) for r in rows]

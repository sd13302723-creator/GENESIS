import sqlite3
from typing import Any, Dict, List, Optional


def mark_scene_opened(conn: sqlite3.Connection, scene_id: int) -> None:
    conn.execute(
        """
        INSERT INTO user_progress (scene_id, completed, score, last_opened)
        VALUES (?, 0, 0.0, CURRENT_TIMESTAMP)
        ON CONFLICT(scene_id) DO UPDATE SET
            last_opened = CURRENT_TIMESTAMP;
        """,
        (scene_id,),
    )
    conn.commit()


def record_scene_progress(
    conn: sqlite3.Connection,
    scene_id: int,
    score: float,
    completed: bool = False,
) -> Dict[str, Any]:
    clamped_score = max(0.0, min(100.0, float(score)))
    completed_int = 1 if completed else 0

    conn.execute(
        """
        INSERT INTO user_progress (scene_id, completed, score, last_opened)
        VALUES (?, ?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(scene_id) DO UPDATE SET
            completed = CASE
                WHEN user_progress.completed = 1 OR excluded.completed = 1 THEN 1
                ELSE 0
            END,
            score = CASE
                WHEN excluded.score > user_progress.score THEN excluded.score
                ELSE user_progress.score
            END,
            last_opened = CURRENT_TIMESTAMP;
        """,
        (scene_id, completed_int, clamped_score),
    )
    conn.commit()
    row = get_scene_progress(conn, scene_id)
    return row if row is not None else {}


def get_scene_progress(conn: sqlite3.Connection, scene_id: int) -> Optional[Dict[str, Any]]:
    row = conn.execute(
        """
        SELECT id, scene_id, completed, score, last_opened
        FROM user_progress
        WHERE scene_id = ?;
        """,
        (scene_id,),
    ).fetchone()
    return dict(row) if row is not None else None


def list_progress(conn: sqlite3.Connection) -> List[Dict[str, Any]]:
    rows = conn.execute(
        """
        SELECT s.code, s.title,
               COALESCE(up.completed, 0) AS completed,
               COALESCE(up.score, 0.0) AS score,
               up.last_opened
        FROM scenes s
        LEFT JOIN user_progress up ON up.scene_id = s.id
        ORDER BY s.id ASC;
        """
    ).fetchall()
    return [dict(r) for r in rows]

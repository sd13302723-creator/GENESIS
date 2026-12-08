import sqlite3
from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class SceneBundle:
    id: int
    code: str
    title: str
    description: Optional[str]
    lessons: List[Dict[str, Any]]
    words: List[Dict[str, Any]]
    phrases: List[Dict[str, Any]]
    dialogues: List[Dict[str, Any]]


def load_scene_bundle(conn: sqlite3.Connection, scene_code: str) -> Optional[SceneBundle]:
    scene_row = conn.execute(
        "SELECT id, code, title, description FROM scenes WHERE code = ?;",
        (scene_code,),
    ).fetchone()
    if scene_row is None:
        return None

    scene_id = scene_row["id"]

    lesson_rows = conn.execute(
        """
        SELECT l.id, l.title, l.lesson_order
        FROM lessons l
        JOIN links_scene_lesson lsl ON lsl.lesson_id = l.id
        WHERE lsl.scene_id = ?
        ORDER BY l.lesson_order ASC, l.id ASC;
        """,
        (scene_id,),
    ).fetchall()

    word_rows = conn.execute(
        """
        SELECT w.id, w.word, w.translation, w.level, w.category
        FROM words w
        JOIN links_word_scene lws ON lws.word_id = w.id
        WHERE lws.scene_id = ?
        ORDER BY w.id ASC;
        """,
        (scene_id,),
    ).fetchall()

    phrase_rows = conn.execute(
        """
        SELECT p.id, p.phrase, p.translation
        FROM phrases p
        JOIN links_phrase_scene lps ON lps.phrase_id = p.id
        WHERE lps.scene_id = ?
        ORDER BY p.id ASC;
        """,
        (scene_id,),
    ).fetchall()

    dialogue_rows = conn.execute(
        """
        SELECT id, character_a, character_b, dialogue_json
        FROM dialogues
        WHERE scene_id = ?
        ORDER BY id ASC;
        """,
        (scene_id,),
    ).fetchall()

    return SceneBundle(
        id=scene_id,
        code=scene_row["code"],
        title=scene_row["title"],
        description=scene_row["description"],
        lessons=[dict(r) for r in lesson_rows],
        words=[dict(r) for r in word_rows],
        phrases=[dict(r) for r in phrase_rows],
        dialogues=[dict(r) for r in dialogue_rows],
    )
